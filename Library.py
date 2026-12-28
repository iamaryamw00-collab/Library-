
#در رابطه با توضیح طراحی کلاس ها و روابط بین انها: من اول از همه کلاس والد BaseUnit رو طراحی کردم که دارای ویژگی __items هست و اون رو مقدار دهی میکنه / کلاس بعدی Book هستش که وظیفه مدیریت تمام اطلاعات کتاب ها یعنی عنوان و نویسنده و شابک و سال ساخت رو مدیریت میکنه/ کلاس بعدیMember هست که ساختارش شبیه کلاس Bookهست و وظیفش میدیریت تمام اطلاعات اعضا یعنی شماره ملی و اسم هست/کلاس اخر library هست که من برای امانت دادن یا پس گرفتن کتاب ها از ارتباط دادن شابک کتاب و شماره ملی اعضای کتابخونه استفاده کردم. 
# در رابطه با روابط بین کلاس ها، اولیش ارث بری هست که سه کلاس Book, Member, library از کلاس والد BaseUnit ارث بری میکنند/ رابطه بعدی، رابطه وابستگی هستش که کلاس library برای معتبر بودن شماره ملی یا شابکی که کاربر وارد میکنه وابسته به کلاس های Book  و Member هستش.

#نحوه استفاده از مفاهیم شی گرایی: من از کپسوله سازی استفاده کردم تا دسترسی مستقیم به داده هارو محدود کنم و با این کار میشه گفت امنیت داده هارو بالا بردم/ قسمت بعدی از ارث بری استفاده کردم که تو قسپت قبل راجبش توضیح دادم. /قسمت بعدی چندریختی و استفاده از دکوراتور ها هست که برای دسترسی امن و خواندنی به متغییر های خصوصی اشیا استفاده شده

#نحوه مدیریت خطاها : برای این بخش من از بلوک هایtry-except استفاده کردم که برای جلوگیری از خطاهای ناشی از پیدا نشدن ایندکس هستش و توی منوی اصلی برنامه هم من یک try-except Exception کلی قرار دادم/ بعدی اعتبار ستجی ورودی ها هست که توی بخش های مثل شابک و سال ساخت کتاب ها یا شماره ملی کاربر ها من isnumeric() رو قرار دادم که در صورت عدد بودن اون عدد رو به اینتیجر تبدیل کنه/ قسمت اخر هم بررسی وجود فایل هست که داخل متد load_from_file با دستور os.path.exists اول ار همه وجود فایل CSV بررسی میشه تا خطا رخ نده

#ساختمان داده های استفاده شده و دلایل انتخاب انها: اولیش لیست هست که من تو اکثر این کد از همین ساختمان داده استفاده کردم و اطلاعات کتاب ها یا اعضا به صورت موازی تو چندین لیست ذخیره شدن، دلیلم برای انتخابشون این بود که ترتیب رو حفظ میکنن و برای استفاده از متد های حذف و اضافه کار رو خیلی ساده میکنن/ مورد بعدی دیکشنری ها هستن که من ب ای مدیریت امانت ها ازش استفاده کردم و دلیلم برای انتخابش این بود که جستجوی وضعیت امانت یک عضو بر اساس شماره ملی با این اساس خیلی سریع انجام میشه /مورد اخر تاپل ها هستن که من در خروجی تابع zip برای جفت کردن اطلاعات لیست های موازی ازش استفاده کردم

#تحلیل پیچیدگی زمانی و الگوریتم ها: من هاز الگوریتم جستجوی خطی استفاده کردم.  یعنی برنامه تک تک عناصر لیست هارو با حلقه for بررسی میکنه تا مقدار مورد نظر رو پیدا کنه./ جستجوی کتاب یا عضو برابر باO(n) هست چون در بدترین حالت باید تمام لیست پیموده شود / در رابطه با افزودن کتاب یا عضو بررسی تکراری بودن با دستور in یا index() نیاز به زمان O(n) داره و همچنین ذخیره فایل در CSV هم O(n) زمان میبره/ در رابطه با حذف کتاب و اعضا هم هر دو در بدترین حالت O(n) زمان نیاز دارند  و همچنین بازنویسی فایل هم O(n) هست/براز نمایش اطلاعات  کتاب ها یا اعضا هم به خاطر پیمایش کل لیست ها با حلقه، پیچیدگی ان O(n) است

#ممنون از توجه شما






#for work by files, we need this modules
import csv
import os

class BaseUnit():
	def __init__(self):
		self.__items = []

#i use inheritance in this class
class Book(BaseUnit):
	
	#books information's lists
	__titles = []
	__writers = []
	__ISBNs = []
	__MadeYears = []

	def __init__(self, title=None, writer=None, ISBN=None, MadeYear=None):
		#use of __init__ function in BaceUnit
		super().__init__()
		#i use encapsulation to limited access
		self.__title = title
		self.__writer = writer
		self.__ISBN = ISBN
		self.__MadeYear = MadeYear
		
	#for seeing objects, i use decoractors
	@property
	def title(self): return self.__title
	
	@property
	def writer(self): return self.__writer
	
	@property
	def ISBN(self): return self.__ISBN
	
	@property
	def MadeYear(self): return self.__MadeYear

	@classmethod
	def get_ISBNs(cls): return cls.__ISBNs.copy()
	
	@classmethod
	def CheckISBN(cls, ISBN):
		return ISBN in cls.__ISBNs

	@classmethod
	def load_from_file(cls):
		
		if not os.path.exists("books.csv"):
			cls.__titles = ['elenor and park', 'summer with jesper']
			cls.__writers = ['rinbow ravel', 'lorel snider']
			cls.__ISBNs = [978600572, 978600462]
			cls.__MadeYears = [2017, 2021]
			cls.save_to_file()
			return
		cls.__titles, cls.__writers, cls.__ISBNs, cls.__MadeYears = [], [], [], []
		
		with open("books.csv", mode='r', encoding='utf-8') as f:
			reader = csv.reader(f)
			next(reader, None)
			
			for row in reader:
				
				if row:
					cls.__titles.append(row[0])
					cls.__writers.append(row[1])
					cls.__ISBNs.append(int(row[2]))
					cls.__MadeYears.append(int(row[3]))

	@classmethod
	def save_to_file(cls):
		
		with open("books.csv", mode='w', newline='', encoding='utf-8') as f:
			writer = csv.writer(f)
			writer.writerow(['Title', 'Writer', 'ISBN', 'MadeYear'])
			
			for t, w, i, m in zip(cls.__titles, cls.__writers, cls.__ISBNs, cls.__MadeYears):
				writer.writerow([t, w, i, m])

	#add books
	def Add(self, title, writer, ISBN, MadeYear):
		self.__title = title
		self.__writer = writer
		self.__ISBN = ISBN
		self.__MadeYear = MadeYear
		
		#titles letters converting to small letters for esayer analaysing
		lowers = []
		
		for i in Book.__titles:
			i = i.lower()
			lowers.append(i)
			
		#if title is duplicate, checking alse writer is duplicate or no
		if title.lower() in lowers:
			
			try:
				x = lowers.index(title.lower())
	
				#for more accuracy we can do check based on ISBN
				if writer == Book.__writers[x]:
					print('ohh, this book is available in library!')
					
				else:
					Book.__titles.append(title)
					Book.__writers.append(writer)
					Book.__ISBNs.append(ISBN)
					Book.__MadeYears.append(MadeYear)
					Book.save_to_file()
					print('your book secsesfully aded!')
					
			except ValueError:
				print('Error: Title index not found!')
				
		else:
			Book.__titles.append(title)
			Book.__writers.append(writer)
			Book.__ISBNs.append(ISBN)
			Book.__MadeYears.append(MadeYear)
			Book.save_to_file()
			print('your book secsesfully added!')
					
	#search books
	def SearchBook(self, m):
		self.m = m
		
		def Search(i, j, h, g, d, o, p, q, l):
			desired = input(f"enter your desired book's information: ")
			#here we find desired topic in main list and find index find index, now we search this index in another lists and add them in new lists
			list1 = []
			list2 = []
			list3 = []
			list4 = []
			
			for k in range(len(j)):
				
				if str(j[k]).lower() == desired.lower():
					list1.append(k)

			for k in list1:
				x = h[k]
				list2.append(x)
				
			for i in list1:
				list3.append(g[i])
				
			for i in list1:
				list4.append(d[i])
			print(f'search result for {desired}:')
			
			if not list1:
				print('No results found.')
				
			else:
				#for better show information, i used zip function
				for a, b, c in zip(list2, list3, list4):
									print(f'{o}: {desired}/ {p}: {a}/ {q}: {b}/ {l}: {c}')
									
		#search based on title
		if m == '1':
			o = 'title'
			p = 'writer'
			q = 'ISBN'
			l = 'Maded Year'
			Search(m, Book.__titles, Book.__writers, Book.__ISBNs, Book.__MadeYears, o, p, q, l)
			
		#search bassed on writer
		elif m == '2':
					o = 'writer'
					p = 'title'
					q = 'ISBN'
					l = 'Maded Year'
					Search(m, Book.__writers, Book.__titles, Book.__ISBNs, Book.__MadeYears, o, p, q, l)
					
		#search bassed on ISBN
		elif m == '3':
					o = 'ISBN'
					p = 'title'
					q = 'writer'
					l = 'Maded Year'
					Search(m, Book.__ISBNs, Book.__titles, Book.__writers, Book.__MadeYears, o, p, q, l)
					
		#search bassed on Maded Year
		elif m == '4':
					o = 'Maded Year'
					p = 'title'
					q = 'writer'
					l = 'ISBN'
					Search(m, Book.__MadeYears, Book.__titles, Book.__writers, Book.__ISBNs, o, p, q, l)
					
		else:
			print('please enter 1,2,3,4')
			
	#delete books
	def DeleteBooks(self, ISBN):
				#deletion is done bassed on ISBN, becuse ISBNs are unique
				if ISBN in Book.__ISBNs:
					
					try:
						#we find desired ISBN index and remove its item in books information's lists
						ISBN_index = Book.__ISBNs.index(ISBN)
						
						if ISBN_index < 2:
							print('Error: This primary book cannot be deleted!')
							return
						Book.__titles.pop(ISBN_index)
						Book.__writers.pop(ISBN_index)
						Book.__ISBNs.pop(ISBN_index)
						Book.__MadeYears.pop(ISBN_index)
						Book.save_to_file()
						print('book secsesfully deleted!')
						
					except (ValueError, IndexError):
						print('Error modifying database lists!')
						
				else:
					print('ISBN not found.')
																																				
	#show library's books
	def ShowBooks(self):
			
			for title, writer, ISBN, MadeYear in zip(Book.__titles, Book.__writers, Book.__ISBNs, Book.__MadeYears):
				print(f"title: {title}  writer: {writer}  ISBN: {ISBN}  Maded year: {MadeYear}")
				

#i use inheritance in this class										
class Member(BaseUnit):
											#members information's lists
											__members_names = []
											__members_IDs = []
                                            
											def __init__(self, name=None, ID=None):
															#use of __init__ function in BaceUnit
															super().__init__()
															#i use encapsulation to limited access
															self.__name = name
															self.__ID = ID
																							
											#for seeing objects, i use decoractors				
											@property
											def name(self): return self.__name
											
											@property
											def ID(self): return self.__ID

											@classmethod
											def get_IDs(cls): return cls.__members_IDs.copy()

											@classmethod
											def CheckID(cls, ID):
												return ID in cls.__members_IDs

											@classmethod
											def load_from_file(cls):
												
												if not os.path.exists("members.csv"):
													
													cls.__members_names = ['Maryam Ghahari']
													cls.__members_IDs = [4901610538]
													cls.save_to_file()
													return
												cls.__members_names, cls.__members_IDs = [], []
												
												with open("members.csv", mode='r', encoding='utf-8') as f:
													reader = csv.reader(f)
													next(reader, None)
													
													for row in reader:
														
														if row:
															
															cls.__members_names.append(row[0])
															cls.__members_IDs.append(int(row[1]))

											@classmethod
											def save_to_file(cls):
												
												with open("members.csv", mode='w', newline='', encoding='utf-8') as f:
													writer = csv.writer(f)
													writer.writerow(['Name', 'ID'])
													
													for name, id_ in zip(cls.__members_names, cls.__members_IDs):
														writer.writerow([name, id_])

											#add members
											def AddMember(self, name, ID):
												self.__name = name
												self.__ID = ID
												
												#here we ckeck to this ID is available or not, if not, we add member
												if not ID in Member.__members_IDs:
													Member.__members_names.append(name)
													Member.__members_IDs.append(ID)
													Member.save_to_file()
													print('member secsesfully added!')
											
											#deleted members
											def DeleteMemmbers(self, ID):
												#here we ckeck to this ID is available or not, if available, we delete member
												if ID in Member.__members_IDs:
													
													try:
														ID_index = Member.__members_IDs.index(ID)
														
														if ID_index < 1:
															print('Error: This primary member cannot be deleted!')
															return
														Member.__members_names.pop(ID_index)
														Member.__members_IDs.pop(ID_index)
														Member.save_to_file()
														print('member secsesfully deleted!')
														
													except (ValueError, IndexError):
														print('Error modifying database lists!')
														
												else:
													print('ID not found!')

											def SearchMember(self, m):
												self.m = m
												
												def Search(i, j, h, o, p):
													desired = input(f"enter your desired member's information: ")
													list1 = []
													list2 = []
													for k in range(len(j)):
														
														if str(j[k]).lower() == desired.lower():
															list1.append(k)

													for k in list1:
														x = h[k]
														list2.append(x)
	
													print(f'search result for {desired}:')
													
													if not list1:
														print('No results found.')
														
													else:
														
														for a in list2:
																			print(f'{o}: {desired}/ {p}: {a}')
																			
												if m == '1':
													o = 'name'
													p = 'ID'
													Search(m, Member.__members_names, Member.__members_IDs, o, p)
													
												elif m == '2':
													o = 'ID'
													p = 'name'
													Search(m, Member.__members_IDs, Member.__members_names, o, p)
													
												else:
													print('please enter 1,2')
												
											def ShowMembers(self):
													
													for name, ID in zip(Member.__members_names, Member.__members_IDs):
														print(f"name: {name}  ID: {ID}")

													
class library(BaseUnit):
	__borrowed_books = {}

	def BorrowBook(self, ID, ISBN):
		
		if not Member.CheckID(ID):
			print("Error: Member ID not found!")
			return
			
		if not Book.CheckISBN(ISBN):
			print("Error: Book ISBN not found!")
			return

		if ID not in library.__borrowed_books:
			library.__borrowed_books[ID] = []
		
		if ISBN in library.__borrowed_books[ID]:
			print("this member already borrowed this book!")
			
		else:
			library.__borrowed_books[ID].append(ISBN)
			print("book secsesfully borrowed!")

	def GiveBackBook(self, ID, ISBN):
		
		if ID in library.__borrowed_books and ISBN in library.__borrowed_books[ID]:
			library.__borrowed_books[ID].remove(ISBN)
			print("book secsesfully given back!")
			
		else:
			print("Record not found! this member did not borrow this book.")

	def ShowBorrowedBooks(self):
		return library.__borrowed_books


Book.load_from_file()
Member.load_from_file()

lib_manager = library()
								
while True:
	try:
		#main menu
		print('welcome to library!')
		menu = input('1-books unit\n2-members unit\n3-library unit\n4-support\n5-exit\n')
		
		if menu == '1':
				#books unit
				while True:
					print('welcome to books unit!')
					menu1 = input('1-search book\n2-add book\n3-delete book\n4-show books\n5-exit\n ')
					
					if menu1 == '1':
						#search based what?
						m = input('1-title\n2-writer\n3-ISBN\n4-Maded year\n')
						x = Book()
						x.SearchBook(m)
						
					elif menu1 == '2':
						#add book
						title = input("please enter your book's title: ")
						writer = input("please enter your book's writer: ")
						ISBN = input("please enter your book's ISBN: ")
						
						#check ISBN and made year is numeric and made year between 1,2027
						if (ISBN.isnumeric()) and (int(ISBN) not in Book.get_ISBNs()):
							MadeYear = input("please enter your book's maded year: ")
							
							if (ISBN.isnumeric()) and(MadeYear.isnumeric()):
								
								try:
									MadeYear = int(MadeYear)
									ISBN = int(ISBN)
									
								except ValueError:
									print('Conversion error!')
									continue
									
								if 0 < MadeYear < 2027:
									x = Book()
									x.Add(title, writer, ISBN, MadeYear)
									
								else:
									print('please enter number between 0 and 2027!')
									continue
									
							else:
								print('oh, please enter number!')
								continue
						else:
							print("oh, book's ISBN is duplicat or ISBN is not number!\nbook is not added!")
							
					elif menu1 == '3':
								ISBN = input("enter book's ISBN: ")
								
								if ISBN.isnumeric():
									x = Book()
									x.DeleteBooks(int(ISBN))
									
								else:
									print('please enter number!')
									
					elif menu1 == '4':
						x = Book()
						x.ShowBooks()
						
					elif menu1 == '5':
						break
						
					else:
						print('please enter 1,2,3,4,5!')
		
		#members unit
		elif menu == '2':
			
			while True:
				print('welcome to members unit! ')
				menu2 = input('1-add member\n2-delete member\n3-search member\n4-show members\n5-exit\n')
				
				#add member
				if menu2 == '1':
					name = input('please enter your name: ')
					ID = input('please enter your ID: ')
					
					#check ID is numeric and not duplicate
					if (ID.isnumeric()) and (int(ID) not in Member.get_IDs()):
							x = Member()
							x.AddMember(name, int(ID))
							
					else:
						print('please enter number or ID is duplicate!')
						
				#delete member		
				elif menu2 == '2':
					ID = input("enter member's ID: ")
					
					if ID.isnumeric():
						x = Member()
						x.DeleteMemmbers(int(ID))
						
					else:
						print('please enter number!')
						
                #search bassed what?
				elif menu2 == '3':
					m = input('1-name\n2-ID\n')
					x = Member()
					x.SearchMember(m)
					
                #show members
				elif menu2 == '4':
					x = Member()
					x.ShowMembers()
					
				elif menu2 == '5':
					
					break
					
				else:
					print('please enter 1,2,3,4,5!')
					
		#library unit
		elif menu == '3':
							while True:
								print('welcome to library unit!')
								menu3 = input('1-borrow book\n2-give back book\n3-show borrowed books\n4-exit\n')
								
								#borrow book
								if menu3 == '1':
									ID = input('enter your ID: ')
									ISBN = input('enter book ISBN: ')
									
									if ID.isnumeric() and ISBN.isnumeric():
										lib_manager.BorrowBook(int(ID), int(ISBN))
										
									else:
										print('please enter number!')
										
								elif menu3 == '2':
									ID = input('enter your ID: ')
									ISBN = input('enter book ISBN: ')
									
									if ID.isnumeric() and ISBN.isnumeric():
										lib_manager.GiveBackBook(int(ID), int(ISBN))
										
									else:
										print('please enter number!')
										
								elif menu3 == '3':
									print(lib_manager.ShowBorrowedBooks())
									
								elif menu3 == '4':
									break
									
								else:
									print('please enter 1,2,3,4!')
							
		elif menu == '4':
			#library's information
			print("library's phone: 021-77822245\nlibrary's email: alzahralibrary@gmail.com")
			
		elif menu == '5':
				print('have a good day, bye')
				break
				
		else:
			print('please enter 1,2,3,4!')
			
	except Exception:
		print('An unexpected menu error occurred!')
	