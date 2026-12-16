# The Bank Statements Analyzer (Chapter 2)

## The Challenge

- Guy wants a piece of software that will automate the processing of his monthly bank statements so they're easy to
  get and not get overwhelmed.

## The Goal

1. Approach the problem in single class first

- See why this is bad and what we can learn from it

2. Learn Single Responsbility Principle

- help in code maintainability

3. Learn Cohesion and Coupling

## Bank Statements Analyzer Requirements

- The bank statements are given in CSV format
  - Date in day, month , year, amount spent, where spent
- Guy wants these queries answered
  - What is the total profit and loss from a list of bank statements?
    - Is it positive or negative?
  - How many bank transactions are there in a particular month?
  - What are his top 10 expenses?
  - What category does he spend most of his money on?

### KISS Principle

- Start with 1st query
  - Need to process CSV file and calculate sum of all amounts
  - this doesn't need to be complex
- <u>KISS (Keep it short and sweet)</u>
  - One single class is fine for just 1 query like in figure 2-1 on p 7.
- Exceptions won't need to be worried about until ch 3
  - what if file doesn't exist
  - what if parsing a loaded file didn't work

### --- Consider the Following ---

- Not everyone separates their values by commas. They'll use different delimiters.
  - some people use tabs or semicolons
  - here, assume commas for simplicity

## Book Code

### Simple One Class Transaction Sum Calculator

#### Solve for the first query: What is the total profit and loss from a list of bank statements?

- Figure 2-1 on p7: Calculating the sum of all statements

```
public class BankTransactionAnalyzerSimple{
    private static final String RESOURCES = "src/main/resources/";

    public static void main(final String... args) throws IOException {
        final Path path = Paths.get(RESOURCES + args[0]);
        final List<String> lines = Files.readAllLines(path);

        double total = 0d;

        for(final String line: lines){
            final String[] columns = line.split(",");
            final double amount = Double.parseDouble(columns[1]);
            total += amount;
        }

        System.out.println("The total for all transactions is "+total);
    }
}
```

##### What's going on code above

1. Pass in csv file as a command line argument to app
2. Path class is path in file system basically
3. Use Files.readAllLines() to return list of lines
4. Parse all the lines one a time by:

- Splitting columns by columns
- Extracting amount
- Parsing amount to a double

5. Add the double to current total
6. Now you have total amount after all the looping through values

##### Consider

- The code works fine but misses corner cases
  - What if file is empty?
  - What if parsing amount failes because data was corrupted?
  - What if statement line has missing data?

##### Error when running the first project

I keep getting this error when running the compiled java class:

```
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 0 out of bounds for length 0
        at src.main.BankTransactionAnalyzerSimple.main(BankTransactionAnalyzerSimple.java:12)
```

What I had in the program was this:

```
public class BankTransactionAnalyzerSimple{
    private static final String RESOURCES = "src/main/resources/sample.csv";

    public static void main(final String... args) throws IOException {
        final Path path = Paths.get(RESOURCES + args[0]);
        final List<String> lines = Files.readAllLines(path);

        double total = 0d;

        for(final String line: lines){
            final String[] columns = line.split(",");
            final double amount = Double.parseDouble(columns[1]);
            total += amount;
        }

        System.out.println("The total for all transactions is "+total);
    }
}
```

Turns out that's not correct. The problem line was this:
`final Path path = Paths.get(RESOURCES + args[0]);`

`args` is basically an empty string. So `args[0]` is empty array when this is running. Hence the `ArrayIndexOutOfBoundsException` when this thing is running.

The way the code looks now the argument would looks like this since concatenation is happening (`final Path path = Paths.get(RESOURCES + args[0]);`):
`src/main/resources/sample.csvMyArgument`

The easiest way to get rid of the error is get rid of the + args[0] since unlike the book I'm calling the file directly. This is what the code looks like now:

```
package src.main;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.List;

public class BankTransactionAnalyzerSimple{
    private static final String RESOURCES = "src/main/resources/sample1.csv";

    public static void main(final String... args) throws IOException {
        final Path path = Paths.get(RESOURCES);
        final List<String> lines = Files.readAllLines(path);

        double total = 0d;

        for(final String line: lines){
            final String[] columns = line.split(",");
            final double amount = Double.parseDouble(columns[1]);
            total += amount;
        }

        System.out.println("The total for all transactions is "+total);
    }
}
```

#### Solve for the Second query : How many bank transactions are there in a particular month?

Since we're staying simple for now. Let's just copy and paste the code from before and replace the logic so it selects given month.

- Figure 2-2: Calculating the sum of Janurary statements

```
        final Path path = Paths.get(RESOURCES);
        final List<String> lines = Files.readAllLines(path);

        double total = 0d;
        final DateTimeFormatter DATE_PATTERN = DateTimeFormatter.ofPattern("dd-MM-yyyy");
        for(final String line: lines){
            final String[] columns = line.split(",");
            final LocalDate date = LocalDate.parse(columns[0], DATE_PATTERN);
            if(date.getMonth() == Month.JANUARY){
                final double amount = Double.parseDouble(columns[1]);
                total += amount;
            }
        }

        System.out.println("The total for all transactions in January is "+total);
```

The entire code looks like this:

```
package src.main;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.time.LocalDate;
import java.time.Month;
import java.time.format.DateTimeFormatter;
import java.util.List;

public class BTASimple2_January{
    private static final String RESOURCES = "src/main/resources/sample1.csv";

    public static void main(final String... args) throws IOException {
        final Path path = Paths.get(RESOURCES);
        final List<String> lines = Files.readAllLines(path);

        double total = 0d;
        final DateTimeFormatter DATE_PATTERN = DateTimeFormatter.ofPattern("dd-MM-yyyy");

        for(final String line: lines){
            final String[] columns = line.split(",");
            final LocalDate date = LocalDate.parse(columns[0], DATE_PATTERN);
            if(date.getMonth() == Month.JANUARY){
                final double amount = Double.parseDouble(columns[1]);
                total += amount;
            }
        }

         System.out.println("The total for all transactions in January is "+total);
    }
}
```

It works just as the first query program does because we just copied and pasted and changed a bit of the logic.

### final Variables

- `final` keyword basically means variable **can't be reassigned**.
  - don't need to use it all the time because it has pros and cons vs not using it
- helps mark what changes in life cycle of program vs what doesn't change
- Little use of final these days since `var` got introduced in java 10
- Also little use when final added to method paramter on abstract methods (intefaces)
  - no body means no real implication /meaning to `final`

#### Consider:

- You could have `final` field that refers to object with **<u>mutable</u>** state, so keyword doesn't guarantee immutability of objectg

## Code Maintainability and Anti-Patterns

- Think about copy and paste approach in Figure 2-2. Not the most maintainable
- Things to think about maintainability (wish list of properties about code you write):
  - It should be simple to locate code responsible for some specific feature
  - It should be simple to udnerstand what code does
  - It should be simple to <u>add</u> or <u>remove</u> new feature
  - It should provide good <u>**encapsulation**</u>
    - Implementation details should be hidden from user of your code so it's easier to udnderstand and make changes
- maintainabilty is important if new eyes are coming to your code
- copy and pasting same code in different places results in <u>**ANTI-PATTERNS**</u>
  - hard to understand coded because you have one giant <u>**God Class**</u>
  - Code that's brittle and easily broken by chagnes because of <u>**code duplication**</u>

### God Class

- An Anti- pattern where one class does EVERYTHING
- Not great becuase one class doing everything means it's hard to tell what the hell it does
  - CAn also be hard becuase changing something specific is made harder to find becuase where does that feature exist in teh God class

### Code Duplication

- what ifs that make the current code (ex 2-2) too brittle to work with
  - what if we're working with JSON
  - what if we need ;more than one format
- KISS principle cannot be abused
  - break down problem in software into sub problems
  - ensure code is easy to udnerstand and maintain: because new people could show up to your code to fix new problems

#### Consider the following

- Don't repeat yourself (DRY)
  - when you reduce repitition in code: you won't need to fix multiple places in your code when fixing logic

## Single Responbsibility Principle

- think of SRP like so:
  - class has responsibility over SINGLE functionality
  - only one SINGLE reason for class to change
- if one class has one funcitionality, then bugs in this functionality won't affect other places (in theory)

### how to apply SRP to 2-2?

#### breaking down functionality in code:

1. reading input
2. parsing input in given format
3. processing result
4. reporting summary of result

- in this chapter we're gonna extra the CSV parser into a separate class from the bank statement analyzer

- <u>Example 2-3</u>: Extracting the parsing logic in separate class

```
public class BankSTatementCSVParser{
    private static final DateTimeFormatter DATE_PATTERN = DateTimeFormatter.ofPattern("dd-MM-yyyy");

    private BankTransaction parseFromCSV(final String line){
      final String[] columns = line.split(",");

      final LocalDate date = LocalDate.parse(columns[0], DATE_PATTERN);

      final double amount = Double.parseDouble(columns[1]);

      final String description = columns[2];

      return new BankTransaction(date, amount, description);
    }

    public List<BankTransaction> parseLinesFromCSV(final List<String> lines){
      final List<BankTransaction> bankTransactions = new ArrayList<>();
      for(final String line: lines){
        bankTransactions.add(parseFromCSV(line));
      }
      return bankTransactions;
    }
}
```

- what is going on here
  - `BankStatementCSVParser` declares 2 methods
  - both methods make `BankTrasaction` objects
    - ex 2-4 is hwere domain class is declared

#### Consider the following

- domain: use of words and terms that match business problem

### The `BankTransaction` class and what it does

- Ex2-4 : a domain class for a bank transaction

```
import java.time.LocalDate;
import java.util.Objects;

public class BankTransaction {
    private final LocalDate date;
    private final double amount;
    private final String description;

    public BankTransaction(final LocalDate date, final double amount, final String description) {
        this.date = date;
        this.amount = amount;
        this.description = description;
    }

    public LocalDate getDate() {
        return date;
    }

    public double getAmount() {
        return amount;
    }

    public String getDescription() {
        return description;
    }

    @Override
    public String toString() {
        return "BankTransaction{" +
                "date=" + date +
                ", amount=" + amount +
                ", description='" + description + '\'' +
                '}';
    }

    @Override
    public boolean equals(Object o){
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        BankTransaction that = (BankTransaction) o;
        return Double.compare(that.amount, amount) == 0 &&
                date.equals(that.date) &&
                description.equals(that.description);
    }

    @Override
    public int hashCode() {
        return Objects.hash(date, amount, description);
    }
}

```

- i can now refactor app app so `BAnkSTatementCSVParser`'s `parseLinesFromCSV` can be used separately so we don't need to touch internal parsing as much
  - full implmentation of this idea in Ex 2-5

### ex 2-5: Uins the bank statement CSV parser (wihtout internal parsing details)

```
final BankStatementCSVParser bankStatementParser = new BankTransactionCSVParser();

final STring fileName = args[0];
final Path path = Paths.get(RESOURCES + fileName);
final List<String> lines = Files.readAllLines(path);

final List<BankTransaction> bankTransactions = bankSTatementParser.parseLinesFromCSV(lines);

System.out.println("The total for all transactions is " + calculateTotalAmount(bankTransactions));
System.out.println("Transactions in Janurary "+ selectMonth(BankTransactions, Month.JANURARY));
```

- My version:

```
package src.main;

import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.time.Month;
import java.util.List;

//ex 2-5
public class UsingBankStatementCSVParser {
     private static final String RESOURCES = "src/main/resources/sample1.csv";
    public static void main(String[] args) {
        final BTACSVParser bankStatementParser = new BTACSVParser();

        final String fileName = args[0];
        final Path path = Paths.get(RESOURCES + fileName);
        final List<String> lines = Files.readAllLines(path);

        final List<BankTransaction> bankTransactions = bankStatementParser.parseLinesFromCSV(lines);

        System.out.println("The total for all transactions is " + calculateTotalAmount(bankTransactions));
        System.out.println("Transactions in January " + selectMonth(bankTransactions, Month.JANUARY));
    }
}

```

### ex 2-6 Processing lists of bank transactions

- `calculateTOtalAmount()` and `selectInMonth()` are declared in this one
  - responsible for processing list of transactions and returning appropriate result

```
package src.main;

import java.util.List;

//ex 2-6
public class CalculateTotalAmount {

    public static double calculateTotal(final List<BankTransaction> bankTransactions) {
        double total = 0d;

        for (final BankTransaction bankTransaction: bankTransactions){
            total += bankTransaction.getAmount();
        }
        return total;
    }

    public static LIst<BankTransaction> selectInMonth(final List<BankTransaction> bankTransactions, final Month month){
        final List<BankTransaction> bankTransactionsInMonth = new ArrayList<>();

        for (final BankTransaction bankTransaction: bankTransactions){
            if (bankTransaction.getDate().getMonth() == month){
                bankTransactionsInMonth.add(bankTransaction);
            }
        }
        return bankTransactionsInMonth;
    }
}

```
