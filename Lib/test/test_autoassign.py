"Test the functionality of auto-assignment of attributes."

import unittest

class ClassTests(unittest.TestCase):
    def test_assign_regular_argument(self):
        class Klass:
            def __init__(self, @value):
                pass

        my_object = Klass(2)
        self.assertEqual(my_object.value, 2)

    def test_assign_works_in_non_init_also(self):
        class Klass:
            def __init__(self, @value):
                pass
            
            def update_value(self, @value):
                pass

        my_object = Klass(2)
        self.assertEqual(my_object.value, 2)
        
        my_object.update_value(10)
        self.assertEqual(my_object.value, 10)
        
    def test_dont_assign_regular_argument_without_autoassign(self):
        class Klass:
            def __init__(self, @value, another_value):
                pass

        my_object = Klass(2, 5)
        self.assertEqual(my_object.value, 2)
        self.assertRaises(AttributeError, getattr, my_object, "another_value")

    def test_assign_multiple_regular_arguments(self):
        class Klass:
            def __init__(self, @value, @another_value):
                pass

        my_object = Klass(2, "fifty")
        self.assertEqual(my_object.value, 2)
        self.assertEqual(my_object.another_value, "fifty")

    def test_assign_posonly_argument(self):
        class Klass:
            def __init__(self, @value, /):
                pass

        my_object = Klass(2)
        self.assertEqual(my_object.value, 2)

    def test_assign_kwonly_argument(self):
        class Klass:
            def __init__(self, *, @value=20):
                pass

        my_object = Klass(value=20)
        self.assertEqual(my_object.value, 20)

    def test_assign_regular_kwonly_argument(self):

        class Klass:
            def __init__(self, a, @b:str, /, c:float, @d, @e:int=1, *, f=2, @g=3):
                pass

        my_object = Klass(1, "2", 3, 4, e=5, f=6)
        self.assertEqual(my_object.b, "2")
        self.assertEqual(my_object.d, 4)
        self.assertEqual(my_object.e, 5)
        self.assertEqual(my_object.g, 3)
        self.assertRaises(AttributeError, getattr, my_object, "a")
        self.assertRaises(AttributeError, getattr, my_object, "c")
        self.assertRaises(AttributeError, getattr, my_object, "f")

    def test_bind_attr_as_only_parameter_raises_syntax_error(self):
        raised = False
        try:
            a = """def fun(@val): pass"""
            exec(a)
        except SyntaxError as e:
            msg = str(e)
            raised = True

        self.assertTrue(raised, "`bind_attr` '@' for first function parameter failed to raise SyntaxError")
        self.assertTrue(msg.startswith("bind_attr '@' in the first function parameter"))

    def test_bind_attr_as_first_param_raises_syntax_error(self):
        raised = False
        try:
            a = """def fun(@param_a, param_b): pass"""
            exec(a)
        except SyntaxError as e:
            msg = str(e)
            raised = True

        self.assertTrue(raised, "`bind_attr` '@' for first function parameter failed to raise SyntaxError")
        self.assertTrue(msg.startswith("bind_attr '@' in the first function parameter"))

    def test_bind_attr_as_first_param_raises_syntax_error_more_bind_attr(self):
        raised = False

        try:
            a = """def fun(@param_a, @param_b): pass"""
            exec(a)
        except SyntaxError as e:
            msg = str(e)
            raised = True

        self.assertTrue(raised, "`bind_attr` '@' for first function parameter failed to raise SyntaxError")
        self.assertTrue(msg.startswith("bind_attr '@' in the first function parameter"))

    def test_bind_attr_as_first_param_kwd_only_raises_syntax_error(self):
        raised = False
        try:
            a = """def fun(*, @first_param_bind_attr:int=245): pass"""
            exec(a)
        except SyntaxError as e:
            msg = str(e)
            raised = True

        self.assertTrue(raised, "`bind_attr` '@' for first function parameter failed to raise SyntaxError")
        self.assertTrue(msg.startswith("bind_attr '@' in the first function parameter"))

    def test_bind_attr_as_first_param_kwd_only_with_extra_params_raises_syntax_error(self):
        raised = False

        try:
            a = "def fun(*, @param_a:int=2, b=10): pass"
            exec(a)
        except SyntaxError as e:
            msg = str(e)
            raised = True

        self.assertTrue(raised, "`bind_attr` '@' for first function parameter failed to raise SyntaxError")
        self.assertTrue(msg.startswith("bind_attr '@' in the first function parameter"))



    def test_bind_attr_as_first_param_raises_syntax_error(self):
        raised = False
    
        try:
            a = """def fun(@param_a:int, @param_b:int=245): pass"""
            exec(a)
        except SyntaxError as e:
            msg = str(e)
            raised = True

        self.assertTrue(raised, "`bind_attr` '@' for first function parameter failed to raise SyntaxError")
        self.assertTrue(msg.startswith("bind_attr '@' in the first function parameter"))


    def test_bind_attr_as_first_param_pos_only_raises_syntax_error(self):
        raised = False

        try:
            a = """def fun(@first_param_bind_attr:int=245,/,): pass"""
            exec(a)
        except SyntaxError as e:
            msg = str(e)
            raised = True

        self.assertTrue(raised, "`bind_attr` '@' for first function parameter failed to raise SyntaxError")
        self.assertTrue(msg.startswith("bind_attr '@' in the first function parameter"))


if __name__ == '__main__':
    unittest.main()
