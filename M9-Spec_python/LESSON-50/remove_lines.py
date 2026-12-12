# Program to remove lines starting with any prefix
file1 = open(r'C:\Users\samai\OneDrive\Documents\Codingal_Learn\webdev course\MODULES\M9-Spec_python\LESSON-50\codingal.txt','r')
file2 = open(r'C:\Users\samai\OneDrive\Documents\Codingal_Learn\webdev course\MODULES\M9-Spec_python\LESSON-50\codingalUpdated.txt','w')

# reading each line from original
# text file
for line in file1.readlines():
	
	# reading all lines that do not
	# begin with "Coding"
	if not (line.startswith('Coding')):
		
		# printing those lines
		print(line)
		
		# storing only those lines that
		# do not begin with "Coding"
		file2.write(line)

# close and save the files
file2.close()
file1.close()
