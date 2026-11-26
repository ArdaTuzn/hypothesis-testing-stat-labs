# Data

Source: Nolan & Speed, *Stat Labs: Mathematical Statistics Through Applications* (Springer, 2000) — datasets published by the authors for educational use.

Put the original files in `data/raw/` with these names:

| File | Dataset | Used in |
|------|---------|---------|
| `mice.txt` | Down Syndrome in Genetically Altered Mice | 01 |
| `videodata.txt` | Video Game Survey | 02 |
| `videoMultiple.txt` | Video Game Survey — multiple-choice answers (Q3, Q4, Q9) | 02 (optional) |
| `hcmv.txt` | Palindromes in CMV DNA | 03 |

> Rename the files to match this table, or change the paths at the top of each notebook.

## Missing-value codes

| Dataset | Code | Meaning |
|---------|------|---------|
| Video Game Survey | `99` | No response |
| Video Game Survey (multiple) | `NA` | Survey missing (4 students) |
| Birth weight (if added later) | `9`, `99`, `999` | Unknown |

## Codebooks

### Down Syndrome Mice
| Variable | Description |
|----------|-------------|
| `DNA` | Chromosome 21 fragment: 1=141G6, 2=152F7, 3=230E8, 4=285E6 |
| `line` | Family line |
| `tg` | 1 = carries extra DNA, 0 = does not |
| `sex` | 1 = male, 0 = female |
| `age` | Age in days at weighing |
| `weight` | Weight in grams (nearest 0.1 g) |
| `cage` | Cage number |

### Video Game Survey
| Variable | Description |
|----------|-------------|
| `time` | Hours played in the week before the survey |
| `like` | 1=Never played, 2=Very much, 3=Somewhat, 4=Not really, 5=Not at all |
| `where` | 1=Arcade, 2=Home system, 3=Home computer, 4=Home computer+system, 5=Arcade+home (one), 6=Arcade+home (both) |
| `freq` | 1=Daily, 2=Weekly, 3=Monthly, 4=Semesterly |
| `busy` | Plays when busy (0/1) |
| `educ` | Thinks games are educational (0/1) |
| `sex` | 0=female, 1=male |
| `age` | Age in years |
| `home` | Computer at home (0/1) |
| `math` | Hates math (0/1) |
| `work` | Hours worked for pay last week |
| `own` | Owns a PC (0/1) |
| `cdrom` | PC has CD-ROM (0/1) |
| `email` | Has email (0/1) |
| `grade` | Expected grade: 4=A … 0=F |

### CMV Palindromes
| Variable | Description |
|----------|-------------|
| `location` | Position of the palindrome's first base pair (genome length ≈ 229,354 bp) |
