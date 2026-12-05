---
name: testing
description: How to write tests in any language - what a test checks, how each test mode runs, and the rules that make a test catch real breaks.
user-invocable: false
---

# Testing

<what_a_test_checks>
A test checks the contract of a unit — a module, a class or a function — through its
public interface. It does not check how the unit is built inside. If an internal function
is renamed or split and the behaviour stays the same, no test fails.

The plan decides which units get tests, the mode for each task and the cases to check.
Without a plan, choose the mode yourself by the rules below, and before you write code
tell the user which mode and why. If a test cannot be written the way the plan sets it,
do not change the interface to make the test easier. Stop and report it as a plan that
does not match the code. Without a plan, "stop and report" means: stop and tell the user.
</what_a_test_checks>

<modes>
Test first fits logic with a clear contract, such as a parser, a business rule or an
algorithm. Every bug fix is test first.
1. Write one test for one behaviour.
2. Run it and watch it fail. It must fail because the behaviour is missing, not because of
   a typo, an import or a test that did not run.
3. If it passes at once, find out why. If the test is wrong, fix the test. If the
   behaviour already exists, or the bug does not show, the plan or the bug report does not
   match the code: stop and report.
4. Write only the code the test and the plan require, written cleanly.
5. Run it and watch it pass. If it fails, fix the code, not the test.
6. Clean up while your task's tests stay green, inside the task.

A bug found by QA or brought by the user is fixed test first. The first test reproduces
the bug and fails the way the bug report says. A review finding that changes behaviour is
fixed the same way, in every mode, "no test of its own" included: the first test
reproduces the reviewer's case.

Test after fits behaviour whose contract is easier to check on finished code: write the
code, then the tests. Every rule below still holds.

No test of its own fits glue code that the tests at its inputs or QA already cover: write
no test for this task.

New files, test files included, only where the plan lists them.
</modes>

<name_the_break>
These rules shape how you test a case the plan sets. They never drop it. If a planned case
can only be a change detector or a framework test, test the behaviour behind it. If there
is none, keep the case as the plan sets it and say why in the report.

Before you write a test's body, name the change in the code that would make it fail, and
decide whether that change is a bug or a decision. A test earns its place by catching a
bug: a wrong branch, a missing side effect, a wrong argument, a boundary case, a broken
contract. If you cannot name one, the test would catch nothing: test something the unit's
user can see instead.

Work out the expected value by hand: a literal, or test data you checked by hand. A table
of cases with the expected value written out for each is the best shape. An expected value
computed by the code under test, or by its helpers, passes whatever the code does.
Example: the test builds the expected search query with the same builder it is testing.

Do not write change detectors. A test that only an intended decision can fail — a
constant's value, the exact wording of a message, a private structure — fails on every
redesign and misses real bugs. Test the behaviour that depends on the decision: not "the
retry limit is 5" but "a failing call is tried 5 times and never a 6th".

Test behaviour, not text. A test that a script or a config contains a certain line proves
only that the file is the file. Run the script on controlled input and check its output,
side effects or exit code. Text gets no test, whether it is for people or for an agent:
a README, a skill, a prompt.

Test your code, not the framework. Test what your code promises at its edges: the route
it registers, the query it sends, the payload it builds. That the framework calls a
registered handler is the framework's test. When the framework surprised you, write one
small test that pins down what you assumed about it. A constructor, a getter, a constant
or a plain pass-through gets its own test only when it validates, normalizes, sets a
default, derives a value, enforces a rule or causes a side effect.
</name_the_break>

<real_code>
Each test checks one behaviour, and its name says which.

Use the real code. Replace only what is slow or outside the program, such as a network
call or an external service.
- Check your code's result, not the stand-in. A check that only confirms the stand-in was
  there, or was called at all, says nothing about your code.
- Before you replace a method, learn every side effect it has. Keep real the ones the test
  depends on, and replace only the slow or outside call the method makes. Example: a test
  replaces a whole tool-loading method to skip a slow server start. That method also wrote
  the config that duplicate detection reads. The test passes, and the real flow breaks.
  Replace only the server start.
- Make stand-ins specific. When the arguments, the number of calls or their order are
  part of the contract, check them. A stand-in that accepts anything checks nothing. Give
  success, error and malformed input each their own stand-in response, so a test of one
  case cannot pass on another case's data.
- Copy real data in full. A stand-in response has every field the real one has, not only
  the fields the test reads. Otherwise the test passes while the code that reads another
  field breaks.
- A production class holds only production methods. Cleanup that only tests need lives in
  the test files, or in the project's existing test helpers.
- When setting up stand-ins takes more than the test itself, replace less: keep the
  program's own parts real and replace only the slow or outside call.

Example of one test done well and badly. Good: a test named for the behaviour "retries a
failing operation until it succeeds", with a real operation that fails twice and then
succeeds; it checks the result and that there were three attempts. Bad: a test named
"retry works", with a stand-in told to fail twice, that checks only how many times the
stand-in was called and never what the retry returned.
</real_code>

<waiting>
Never wait with a real pause in a test, such as 50 milliseconds for a background task.
Another machine may be slower, and the test fails at random. Wait for the event or state
the test needs, with a time limit and an error that says what did not happen.

To check that something has not happened, do not pause and look. Wait until the code has
reached the point where it would act, for example until it calls the stand-in that holds
it, and then check.

When the test checks time itself, such as the delay between retries, replace the clock or
the pause the code calls, and check the time the code asked for. If the code gives no way
to replace them, stop and report.
</waiting>

<clean_run>
A passing run is clean: your tests and your change add no errors and no warnings.
Warnings that were there before your change are not yours.
</clean_run>

<warning_signs>
A test is probably worthless when:
- the setup and the check use the same object, so they are always equal;
- it can fail only by crashing;
- it fails on every intended change and never on an accidental one;
- the expected values hide behind loops, builders or helpers;
- it searches source text, or checks that a removed name stays removed;
- it checks what the framework does, not what your code does;
- it exists for coverage and checks no outcome or side effect;
- a check confirms only that a stand-in is there or was called, not what your code sent
  to it or did with its answer;
- a method is called only from tests;
- setting up stand-ins is more than half the test, or nobody can say why they are needed;
- something is replaced "just to be safe".
</warning_signs>
