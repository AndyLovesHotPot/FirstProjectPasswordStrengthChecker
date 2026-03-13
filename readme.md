# Python Password Checker Security Toolkit

This  is a Python tool that checks password strngths using complexity policies, entropy calculations for complexity requirements, 
and a common password detection using rockyou common password database and a Bloom filter to optimise file reading.
This ultimately helps with secure passwords and helps prevent password spraying through weak or cmmonly used passwords. 

# Features
 - common check password for length (8 chars), uppercase, lowercase, number and special characters
 - calculate password entropy (randomness) and give it a strength rating
 - Checked against a large list of cmmon passswords (rockyou db) and using a memory efficient (Bloom Filter)
 - Loops until a strong, uncommon password is entered

# requirements
 - ensure python 3.10+ 
 - install required libaries: 
    - pip install plybloom - live

# Usage
 - Put your password list in the same folder as your python project
 - Run the script
 - simply enter passwords to test strenght and compliance

 # Example 
 Enter your password: password123
This password appears in the common password list

Enter your password: hdfGbdu^&04
Entropy: 72.1 | Strength: Strong
Password accepted

# Notes
- Works best with large password lists like rockyou.txt
- Future improvements:
  - Improve GUI
  - Add bulk password insert function
  