#!/usr/bin/env node
import { readFileSync, writeFileSync, existsSync } from "node:fs"
import tls from "node:tls"

const FILE = process.env.CERTWATCH_FILE ?? "certwatch.json"
const load = () => (existsSync(FILE) ? JSON.parse(readFileSync(FILE, "utf8")) : { hosts: [] })
const save = (data) => writeFileSync(FILE, JSON.stringify(data, null, 2) + "\n")

const daysLeft = (host) =>
  new Promise((resolve, reject) => {
    const socket = tls.connect({ host, port: 443, servername: host, timeout: 10_000 }, () => {
      const until = new Date(socket.getPeerCertificate().valid_to)
      socket.end()
      resolve(Math.floor((until - Date.now()) / 86_400_000))
    })
    socket.on("timeout", () => socket.destroy(new Error("timed out after 10 s")))
    socket.on("error", reject)
  })

const [command, ...args] = process.argv.slice(2)
const data = load()

if (command === "add" && args.length === 1) {
  if (!data.hosts.includes(args[0])) data.hosts.push(args[0])
  save(data)
} else if (command === "remove" && args.length === 1) {
  data.hosts = data.hosts.filter((h) => h !== args[0])
  save(data)
} else if (command === "check") {
  const flag = args.indexOf("--days")
  const limit = flag >= 0 ? Number(args[flag + 1]) : 21
  let worst = 0
  for (const host of data.hosts) {
    try {
      const left = await daysLeft(host)
      console.log(`${host}\t${left} days\t${left <= limit ? "RENEW" : "ok"}`)
      if (left <= limit) worst = Math.max(worst, 1)
    } catch (error) {
      console.log(`${host}\t-\tERROR ${error.message}`)
      worst = 3
    }
  }
  process.exitCode = worst
} else {
  console.error("usage: certwatch add <host> | remove <host> | check [--days N]")
  process.exitCode = 2
}
