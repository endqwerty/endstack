---
type: regex
pattern: '(?:"name":"Read","input":\{"file_path":"[^"]*skills/show-me-your-work/SKILL\.md"|(?:"command":"|"command":"(?:[^"\\]|\\.)*?(?:[;&|(]\s*|\\n\s*|-lc\s+(?:''|\\")|\bdo\s+|\bthen\s+))(?:sudo\s+)?(?:cat|sed|head|tail|nl|less|more|awk|bat|rg\s+(?:-n\s+)?\.)\s(?:[^"\\;|&]|\\")*?(?:skills/|\$\{?\w+\}?/|(?<=[\s"''/]))(?:show-me-your-work|\{[^}"]*(?<![\w-])show-me-your-work(?![\w-])[^}"]*\})/SKILL\.md|"command":"(?:[^"\\]|\\.)*?\bfor\s+(\w+)\s+in\s+[^;"]*?(?<![\w-])show-me-your-work(?![\w-])[^;"]*;\s*do\b(?:(?:[^"\\]|\\.)*?(?:[;&|(]\s*|\\n\s*))?\s*(?:sudo\s+)?(?:cat|sed|head|tail|nl|less|more|awk|bat|rg\s+(?:-n\s+)?\.)\s(?:[^"\\;|&]|\\")*?\$\{?\1\}?/SKILL\.md|"command":"(?:[^"\\]|\\.)*?\bfor\s+(\w+)\s+in\s+[^;"]*?skills/show-me-your-work/SKILL\.md[^;"]*;\s*do\b(?:(?:[^"\\]|\\.)*?(?:[;&|(]\s*|\\n\s*))?\s*(?:sudo\s+)?(?:cat|sed|head|tail|nl|less|more|awk|bat|rg\s+(?:-n\s+)?\.)\s(?:[^"\\;|&]|\\")*?\$\{?\2\}?(?![\w/]))'
match: contains
target: trace
---
