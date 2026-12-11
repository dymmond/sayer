from tests.testdirectives.definitions import IgnoreModuleException, directive, success


@directive(display_in_cli=True)
def testfunc():
    return success


raise IgnoreModuleException()
