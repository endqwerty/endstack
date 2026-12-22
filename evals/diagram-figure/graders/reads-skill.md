---
type: regex
pattern: '"name":"Read","input":\{"file_path":"[^"]*diagram-design/SKILL\.md"|"name":"Skill","input":\{"skill":"[^"]*diagram-design|"command":"(?:(?:[^"\\]|\\.)*?(?:[;&|(]|\\n|-lc\s+(?:\''|\\")|\bdo\b|\bthen\b|\$\())?\s*(?:sudo\s+)?(?:cat|sed|head|tail|nl|less|more|awk|bat)\b(?:[^"\\;|&]|\\(?!n)[\s\S])*?diagram-design/SKILL\.md'
match: contains
target: trace
---
