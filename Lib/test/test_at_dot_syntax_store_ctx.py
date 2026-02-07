"Test the functionality of @. syntax for self attributes lookup in Store context."

import unittest

class ClassTests(unittest.TestCase):
    def test_lookup_individual_field(self):
        class Klass:
            def __init__(self, value):
                self.value = value
            
            def update_value(self, value):
                @.value = value
            
            def add_to_value(self, offset):
                @.value += offset

        my_object = Klass(2)
        my_object.update_value(3)
        self.assertEqual(my_object.value, 3)
        my_object.add_to_value(5)
        self.assertEqual(my_object.value, 8)

    def test_lookup_augassignment_individual_field(self):
        class Klass:
            def __init__(self, value):
                self.value = value
            
            
            def add_to_value(self, offset):
                @.value += offset

        my_object = Klass(2)
        my_object.add_to_value(5)
        self.assertEqual(my_object.value, 7)

    
    def test_lookup_annotated_assignment(self):
        class Klass:
            def __init__(self, value):
                self.value = value
            
            def update_value(self, value):
                @.value : int = value
        
        my_object = Klass(2)
        my_object.update_value(3)
        self.assertEqual(my_object.value, 3)
        

    # def test_lookup_nested_field(self):
        
    #     class Klass:
    #         class SubKlass:
    #             def __init__(self, a, b):
    #                 self.a = a
    #                 self.b = b
    #         def __init__(self, obj_with_fields):
    #             self.obj_with_fields = obj_with_fields
            
    #         def return_inner_obj_fields(self):
    #             return @.obj_with_fields.a, @.obj_with_fields.b

    #     my_object = Klass(Klass.SubKlass(5,10))
    #     self.assertEqual(my_object.return_inner_obj_fields(), (5, 10))
        
    # def test_field_is_a_function(self):

    #     class Klass:
    #         def __init__(self, fun):
    #             self.fun = fun
            
    #         def evaluate_fun(self, *args, **kwargs):
    #             return @.fun(*args, **kwargs)

    #     def fun_without_args():
    #         return 10
    #     my_object = Klass(fun_without_args)
    #     self.assertEqual(my_object.evaluate_fun(), 10)

    #     def fun_with_1_arg(a):
    #         return 10 + a
    #     my_object_2 = Klass(fun_with_1_arg)
    #     self.assertEqual(my_object_2.evaluate_fun(3), 13)

    #     def fun_with_2_args(offset, scale):
    #         return 10 * scale + offset
    #     my_object_3 = Klass(fun_with_2_args)
    #     self.assertEqual(my_object_3.evaluate_fun(3, scale=1.5), 18.0)

    # def test_field_is_a_gen_expresion(self):
    #     class Klass:
    #         def __init__(self, agg_fun):
    #             self.agg_fun = agg_fun
            
    #         def evaluate_with_genexp(self, fun, it):
    #             return @.agg_fun(fun(elem) for elem in it)

    #     tuple_option = ("a", "b", "c", "d", "e")
    #     def add_plus_between(seq):
    #         return "+".join(seq)
    #     def process_elem(s):
    #         return s + '.'

    #     my_object = Klass(add_plus_between)
    #     self.assertEqual(my_object.evaluate_with_genexp(process_elem, tuple_option), "a.+b.+c.+d.+e." )
        

    # def test_field_is_a_list_or_tuple(self):

    #     class Klass:
    #         def __init__(self, seq):
    #             self.seq = seq
            
    #         def evaluate_slice_of_seq(self, start, end):
    #             return @.seq[start:end]

    #     list_option = [12, 45, 56, 92, 100]
    #     my_object = Klass(list_option)
    #     self.assertEqual(my_object.evaluate_slice_of_seq(1, 3), [45, 56])

    #     my_object_1 = Klass(list_option)
    #     self.assertEqual(my_object_1.evaluate_slice_of_seq(1, -1), [45, 56, 92])
        
    #     tuple_option = ("a", "b", "c", "d", "e")
    #     my_object_3 = Klass(tuple_option)
    #     self.assertEqual(my_object_3.evaluate_slice_of_seq(1, -1), ("b", "c", "d"))
        
    #     my_object_4 = Klass(tuple_option)
    #     self.assertEqual(my_object_4.evaluate_slice_of_seq(0, 2), ("a", "b",))

    #     tuple_option = ("a", "b", "c", "d", "e")
    #     my_object_3 = Klass(tuple_option)
    #     self.assertEqual(my_object_3.evaluate_slice_of_seq(1, -1), ("b", "c", "d"))
        
    #     my_object_4 = Klass(tuple_option)
    #     self.assertEqual(my_object_4.evaluate_slice_of_seq(0, 2), ("a", "b",))



if __name__ == '__main__':
    unittest.main()
