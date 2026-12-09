# Book Wise Discovery Engine

Book Wise is a console-based book discovery application developed
in Python as part of the Level 5 Computational Thinking and Design
module.

The application allows users to search, filter and discover books
from a dataset containing approximately 52,000 book records.

Different searching and sorting algorithms are used and compared
to improve search performance and reduce unnecessary searching.

---

## Project Objectives

- Load, clean and validate book records from a CSV file.
- Search books using different attributes.
- Combine multiple filters through advanced search.
- Recommend books with similar page counts.
- Implement and compare different searching algorithms.
- Measure search time, records examined and index storage.
- Provide a simple and user-friendly console interface.

---

## Features

### Exact-Match Filtering

- Search by title, author, genre and character name.
- Ignore differences between uppercase and lowercase letters.
- Remove unnecessary spaces from user input.

### Numerical Range Filtering

- Search by page count.
- Search by publication year.
- Search by rating.
- Search by price.
- Search using minimum and maximum values.

### Advanced Search

- Combine text and numerical filters.
- Display the number of matching books after each filter.
- Return books that match all selected conditions.

### Similar Books

- Find other books written by the same author.
- Find up to ten books with the closest page counts.
- Exclude the selected book from its recommendations.
- Handle books with equal page-count differences.

### Data Preparation

- Load and validate CSV records.
- Remove duplicate book IDs.
- Handle missing and invalid information.
- Convert numerical values into suitable data types.
- Clean genre and character lists.

### User Interface

- Coloured console output.
- Menu-driven navigation.
- Clear instructions and error messages.
- Search results displayed in groups of ten.
- Search execution time displayed in milliseconds.

### Performance Benchmarking

- Compare baseline and optimised algorithms.
- Measure average search execution time.
- Compare the number of records examined.
- Measure additional index storage.
- Check that both approaches return the same results.

---

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Main programming language |
| CSV | Storage of book records |
| csv | Reading the CSV dataset |
| timeit | Comparing algorithm execution times |
| monotonic | Measuring individual search times |
| sys.getsizeof | Measuring the size of indexes |
| textwrap | Formatting long text |
| ANSI escape codes | Coloured console output |
| Git | Version control |
| Visual Studio Code | Development environment |

The application uses Python's standard library.
No external packages are required.

---

## Project Structure

```text
BookWise/
│
├── main.py                  # Main menu and application startup
├── book.py                  # Book class and data cleaning
├── data_loader.py           # Dataset loading and validation
├── match_filtering.py       # Exact-match searches
├── range_filtering.py       # Numerical searches and merge sort
├── similarity_discovery.py  # Similar book recommendations
├── top_k.py                 # Sorting and selecting closest books
├── search_input.py          # User input and validation
├── search_menu.py           # Managing search operations
├── display.py               # Formatting and displaying results
├── benchmark.py             # Algorithm performance comparison
├── test_data_preparation.py # Data preparation testing
├── best_books.csv           # Book dataset
├── .gitignore               # Files excluded from Git
└── README.md                # Project documentation
```

The project is divided into separate files to make the code
easier to understand, maintain and modify.

Each file has a specific responsibility within the application.

---

## Dataset Source

Book Wise uses the Best Books Ever Dataset provided by
Mostafapoor (2024) through Kaggle.

The original dataset creator is acknowledged in accordance
with the dataset's attribution requirements. 

Reference:
Mostafapoor, P. (2024) Best Books Ever Dataset.
Available at:
https://www.kaggle.com/datasets/pooriamst/best-books-ever-dataset

The original dataset contains 52,478 book records and 25 attributes, including textual, numerical and list-based information.

### Book Information

| Attribute | Description |
|-----------|-------------|
| Book ID | Unique identifier of a book |
| Title | Name of the book |
| Author | Author of the book |
| Genres | Genres associated with the book |
| Pages | Number of pages |
| Publication Date | Publication date of the book |
| Publication Year | Year extracted from the publication date |
| Rating | Book rating out of five |
| Price | Price of the book |
| Characters | List of character names |

### Data Preparation

The `DataLoader` class reads the CSV file and converts each
record into a Book object.

The Book class cleans and validates the information before
it is used for searching.

The following preparation steps are performed:

- Remove unnecessary spaces from book information.
- Check that the book ID and title are available.
- Remove duplicate book IDs.
- Replace missing author names with "Unknown".
- Convert page counts into integers.
- Convert ratings and prices into floating-point numbers.
- Reject invalid page counts, ratings and prices.
- Extract publication years from publication dates.
- Convert two-digit years into four-digit years.
- Remove empty and duplicate genres and characters.
- Store missing or invalid numerical values as None.

Books with missing numerical values can still be used for
other searches, such as title, author or genre searches.

### Data Loading Results

| Description | Records |
|-------------|--------:|
| Original CSV records | 52,478 |
| Rejected book records | 0 |
| Duplicate book IDs removed | 54 |
| Successfully loaded books | 52,424 |

---

## Installation Guide

### 1. Install Python

The application was developed using Python 3.13.

Download Python from:

https://www.python.org/downloads/

During installation, enable the "Add Python to PATH" option.

Check that Python is installed by running:

```bash
python --version
```

### 2. Open the Project Folder

Extract the project ZIP folder and open it using Visual Studio Code
or a terminal.

Make sure that `best_books.csv` is located in the same folder
as the Python files.

Navigate to the project folder if required:

```bash
cd BookWise
```

### 3. Dependencies

No external Python packages are required because the application
uses Python's standard library.

### 4. Run the Application

Open the terminal and run:

```bash
python main.py
```

### 5. Application Startup

When the application starts, it loads the CSV dataset, creates
Book objects, validates the records and removes duplicate IDs.

It then creates dictionary indexes and sorted numerical indexes
before displaying the main menu.

Preparing the indexes at the beginning avoids rebuilding them
every time the user performs a search.

---

## How to Use the Application

### Main Menu

The application displays the following menu:

```text
WELCOME TO BOOK WISE

Please select a category for your book search:

1. Title
2. Author
3. Genre
4. Page count
5. Publication year
6. Rating
7. Price
8. Character name
9. Advanced search
10. Similar books
0. Exit
```

The user enters the number corresponding to the required
search category.

---

## Exact-Match Filtering

Exact-match filtering allows users to search for books using
their title, author, genre or character name.

The application ignores differences in capitalisation and removes
unnecessary spaces from the search input.

For example, to search for Horror books:

1. Select option 3 from the main menu.
2. Enter Horror.
3. View the matching books.

Dictionary indexes are used to retrieve matching books without
scanning the complete dataset.

A linear search method is also implemented for performance
comparison.

---

## Numerical Range Filtering

Numerical range filtering allows users to search for books
using page count, publication year, rating and price.

Merge sort is used to arrange books by their numerical values.

Binary search is then used to find the start and end positions
of the requested range.

### Page-Count Search

The user can select one of the following predefined ranges:

- 0-50 pages
- 51-100 pages
- 101-200 pages
- Over 200 pages

### Custom Numerical Search

For publication year, rating and price, the user enters
a minimum and maximum value.

For example:

```text
Enter minimum rating: 4
Enter maximum rating: 5
```

The application returns books with ratings between 4 and 5,
including both values.

Books with missing numerical information are excluded from
the corresponding numerical searches.

---

## Advanced Search

Advanced search allows users to combine multiple filters
to find more specific results.

For example, a user can search for books that:

- Belong to the Fantasy genre.
- Have between 100 and 300 pages.
- Have a rating between 4 and 5.

The application compares book IDs from each search and keeps
only books that match all selected filters.

The number of matching books is displayed after each filter.

The user selects option 0 to finish adding filters and
display the final results.

---

## Similar Books

The application allows users to find related books by author
or page count.

The user first enters the full title of a book.

If multiple books have the same title, the application allows
the user to select the correct book from a numbered list.

The following options are then displayed:

```text
1. More books by this author
2. Books with a similar page count
0. Back to main menu
```

### Author-Based Recommendations

The application uses dictionary searching to find other books
written by the same author.

The selected book is excluded from the results.

### Page-Count Recommendations

The application uses binary search to locate books with page
counts close to the selected book.

The absolute difference between the selected book's page count
and each candidate's page count is calculated.

The Top-K component then selects up to ten books with the
smallest page-count differences.

Books with missing page counts and the selected book itself
are excluded from the recommendations.

---

## Algorithms and Data Structures

Different algorithms and data structures are used to improve
search performance and reduce unnecessary searching.

### Linear Search

Linear search checks book records one at a time to find
matching books.

It is simple to implement but can be slow when searching
a large dataset.

It is used as a baseline when comparing the performance of
other searching methods.

### Dictionary-Based Searching

Dictionaries store searchable values as keys and matching
books as their associated values.

For example, the key "horror" stores a list of books that
belong to that genre.

Dictionary searching was selected because it allows matching
books to be retrieved without checking every book individually.

### Merge Sort

Merge sort divides a list into smaller lists, sorts them and
merges them back together in the correct order.

The application uses merge sort to arrange books by:

- Page count.
- Publication year.
- Rating.
- Price.
- Page-count differences for recommendations.

Merge sort was selected because it provides consistent
performance when sorting large lists.

It also prepares numerical indexes for binary searching.

### Binary Search

Binary search works by repeatedly dividing a sorted list
into smaller sections.

Instead of checking every book, it compares the middle
value and continues searching in the relevant section.

The application uses binary search to find numerical range
boundaries and locate books with similar page counts.

### Nearest-Neighbour Searching

Nearest-neighbour searching is used to find books with page
counts close to the selected book.

The application uses binary search to find the starting
position within the sorted page-count index.

It then examines nearby books instead of scanning the
complete dataset.

### Top-K Selection

Merge sort is used to arrange candidate books according
to their page-count differences, from the smallest to
the largest difference.

List slicing is then used to select the first ten books
from the sorted list.

When books have equal page-count differences, their page
counts and book IDs are compared to maintain a consistent
order of recommendations.

If fewer than ten suitable books are available, all available
matches are returned.

---

## Data Structures Used

| Data Structure | Purpose |
|----------------|---------|
| Lists | Store books, indexes and search results |
| Dictionaries | Store searchable values and book IDs |
| Sets | Check unique values and combine search results |
| Tuples | Store numerical ranges and comparison values |
| Objects | Represent individual books |

---

## Alternative Algorithms Considered

| Task | Selected Approach | Alternative |
|------|-------------------|-------------|
| Exact-match filtering | Dictionary lookup | Linear search |
| Numerical range filtering | Binary search | Linear search |
| Numerical sorting | Merge sort | Insertion sort |
| Similarity discovery | Sorted list and binary search | Brute-force search |
| Top-K selection | Merge sort and list slicing | Heap-based selection |

Dictionary lookup was selected instead of linear search
because it avoids scanning the complete dataset.

Binary search was selected because numerical values can be
sorted before searching.

Merge sort was selected instead of insertion sort because
it provides better performance when sorting large lists.

The optimised nearest-neighbour approach was selected
instead of brute force because it examines fewer books.

Merge sort was also selected for Top-K selection because
it is already used within the project and provides a clear
way of sorting candidate books.

Heap-based selection is another possible approach that
could be more efficient when only a small number of results
is required.

---

## Time Complexity

| Algorithm | Time Complexity |
|-----------|-----------------|
| Linear search | O(n) |
| Dictionary lookup | O(1) on average |
| Insertion sort | O(n²) worst case |
| Merge sort | O(n log n) |
| Binary search | O(log n) |

The letter n represents the number of items being processed.

Top-K selection uses merge sort to order the candidate books
before selecting the first ten results.

The complexity of sorting these candidates is O(n log n),
where n represents the number of candidate books.

Numerical range searching also requires retrieving the
matching books after finding the range boundaries.

Dictionary lookup does not include the time required
to display all matching results.

---

## Result Display and Navigation

Search results are displayed in groups of ten to make
large numbers of results easier to read.

The displayed information includes:

- Title
- Author
- Publication year
- Page count
- Rating
- Price
- Genres
- Characters
- Book ID

The application also displays the current number of books
being shown and the total number of matching results.

For example:

```text
Showing books 1-10 of 2903:
```

The user can press Enter to display the next ten books or
enter 0 to return when prompted.

Missing book information is displayed using text such as
"Unknown" or "None listed".

---

## Validation and Error Handling

The application includes validation and error handling to
prevent invalid information from affecting search results.

### Data Validation

- Check mandatory book IDs and titles.
- Check for duplicate book IDs.
- Reject page counts that are zero or negative.
- Check that ratings are between 0 and 5.
- Reject negative and invalid prices.
- Validate publication years.
- Remove empty and duplicate genres and characters.

### User Input Validation

- Check invalid menu selections.
- Check numerical input.
- Validate minimum and maximum search values.
- Handle empty search inputs.
- Check invalid book selections.
- Handle searches with no matching books.

### Error Handling

Try and except blocks are used to handle errors such as
invalid numerical conversions and problems when loading
the CSV dataset.

Clear error messages are displayed to help the user
understand the problem.

---

## User Interface

ANSI escape codes are used to display coloured text in
the console.

### Coloured Output

- Red for error messages.
- Green for the number of displayed results.
- Yellow for menu numbers and author names.
- Cyan for book titles.
- Magenta for search execution times.

The application also uses consistent menus, clear instructions
and formatted text to improve readability.

---

## Testing

The application was tested using manual functional testing,
data preparation testing and performance benchmarking.

### Manual Functional Testing

Manual testing was carried out by running `main.py` and
entering valid and invalid user inputs.

The following areas were tested:

- Exact-match searches.
- Numerical range searches.
- Advanced searches.
- Similar book recommendations.
- Invalid menu selections.
- Invalid numerical inputs.
- Searches with no matching books.
- Minimum and maximum range values.
- Result display and navigation.

The actual behaviour of the application was compared with
the expected behaviour.

### Data Preparation Testing

The `test_data_preparation.py` file is used to check
whether book information is correctly cleaned and validated.

Testing includes:

- Duplicate book IDs.
- Missing and invalid page counts.
- Missing and invalid ratings.
- Missing and invalid prices.
- Invalid publication years.
- Duplicate genres and characters.
- Missing mandatory fields.

Both fictional book records and the complete CSV dataset
are used during testing.

Run the data preparation tests using:

```bash
python test_data_preparation.py
```

The results are printed in the terminal for manual inspection.

---

## Performance Benchmarking

The `benchmark.py` file compares the baseline and optimised
searching algorithms using the complete dataset.

The following comparisons are performed:

- Linear search against dictionary searching.
- Linear search against binary range searching.
- Brute-force searching against optimised similarity searching.

Each algorithm is executed 20 times to calculate its
average search execution time.

Before comparing execution times, the benchmark checks
that both approaches return the same results.

The dataset and indexes are prepared before timing begins
so that data loading and index creation are not included
in search execution times.

### Running the Benchmark

```bash
python benchmark.py
```

### Benchmark Results

The searching algorithms were tested using 52,424 book records.

Each search was executed 20 times, and the average execution
time was calculated to reduce the effect of timing variations.

| Search | Baseline Time (ms) | Optimised Time (ms) |
|--------|-------------------:|--------------------:|
| Horror genre | 94.3198 | 0.0011 |
| 51-100 pages | 7.2183 | 0.0228 |
| Similar books | 443.0906 | 2.6406 |

The book selected for similarity searching was Open Secrets,
which contains 304 pages.

### Search Checks

| Search | Baseline | Optimised |
|--------|---------:|-----------|
| Genre search | 52,424 | Direct dictionary lookup |
| Page-count search | 52,424 | 31 binary-search checks |
| Similarity search | 52,424 | 807 search checks |

The page-count search checks were used to find the start
and end positions of the requested range.

The similarity search checks include binary search and
the examination of nearby books.

### Additional Index Memory

| Index | Additional Memory |
|-------|------------------:|
| Genre dictionary | 3,559,808 bytes |
| Sorted page-count list | 444,376 bytes |

The similarity search uses the same sorted page-count list
as the numerical range search.

These measurements represent the size of the measured
index structures, not the total memory used by the application.

### Evaluation

The results show that the optimised algorithms performed
faster than the baseline algorithms for the tested searches.

Dictionary searching avoids examining every book individually,
while binary search reduces the number of checks required
to find matching books. Merge sort provides a clear way of sorting recommendation candidates, although these approaches require additional memory to store the indexes.

---

## Current Limitations

- Exact-match searches require the complete search value.
- Partial title searching is not supported.
- Books with missing numerical values are excluded from
  the corresponding numerical searches.
- Similarity recommendations are based mainly on page
  count rather than book content.
- Publication date parsing may not correctly handle every
  possible date format.
- Numerical and dictionary indexes require additional memory.
- Merge sort arranges all recommendation candidates even
  when only ten results are required.
- Benchmarking is limited to selected search examples.

---

## Ethical Considerations

### Dataset Bias

The dataset may contain more books from certain authors,
genres, languages or cultures than others.

This can affect the variety of books available in search
results and recommendations.

### Data Accuracy

Some book records contain missing or invalid information.

The application handles these values without creating
false numerical information.

However, it depends on the accuracy of the original dataset.

### Resource Usage

Repeatedly searching the complete dataset requires additional
processing.

The application uses indexes and optimised algorithms
to reduce unnecessary searching.

### Recommendation Limitations

Books with similar page counts are not necessarily similar
in content, quality or genre.

Users should understand that page-count recommendations
are based on book length rather than personal preferences.

---

## Future Improvements

Possible future improvements include:

- Support partial title and author searches.
- Improve publication date parsing.
- Recommend books using multiple attributes.
- Develop a graphical user interface.
- Allow users to sort search results.
- Export search results to CSV.
- Compare merge sort with heap-based Top-K selection.
- Perform benchmarking using more search examples.
- Measure total application memory usage.
- Perform more detailed testing.

---

## Learning Outcomes

This project demonstrates practical knowledge of:

- Python programming.
- Object-oriented programming.
- Classes and objects.
- CSV file handling.
- Data cleaning and validation.
- Lists, dictionaries, sets and tuples.
- Linear search.
- Binary search.
- Merge sort.
- Nearest-neighbour searching.
- Top-K selection.
- Algorithm selection and comparison.
- Time and space complexity.
- Performance benchmarking.
- Input validation and error handling.
- Manual software testing.
- Modular software development.
- Git version control.

---

## Author

Developed as part of the Level 5 Computational Thinking
and Design module.

FdSc Software Development.

---

## Licence

This project is intended for educational purposes.