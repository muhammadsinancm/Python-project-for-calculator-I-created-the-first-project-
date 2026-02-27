import itertools
import os

for stop in itertools.count():
    class the_main:

        def cleare_screen(self):

            os.system('cls' if os.name == 'nt' else 'clear')
            self.start()
            self.one1()

        def start(self):
            for i in range(1):

                aq = []

                az = int(input('enter'))
                aq.append(az)

                sta = sum(aq)
                print(sta)

                while True:

                    clear_1 = input('C/A')
                    if clear_1.lower() == 'c':
                        self.cleare_screen()
                        print('clear')
                        break
                    else:
                        print('')

                    set = int(input('YOUR SELECTION\n1\t2\t3\t4\n'))
                    # THIS ADDITION SUB

                    selection_clear = input('C/A')
                    for i in itertools.count():
                        if selection_clear.lower() == 'c':
                            self.cleare_screen()

                        else:
                            print('')

                            if set == 1:
                                print('ENTER NOW\n7\t8\t9\t* 3\n4\t5\t6\t- 2\n1\t2\t3\t+ 1\n0\t\t.\t/ 4\n')

                                a1 = []
                                for i in range(1):
                                    ap1 = int(input('enter +'))
                                    a1.append(ap1)

                                    lo = sta
                                    loc = sum(a1)
                                    lock = lo + loc
                                    print(lock)

                                    while True:

                                        clear_1 = input('C/A')
                                        if clear_1.lower() == 'c':
                                            self.cleare_screen()

                                        else:
                                            self.one_for_addition(lock)



                            elif set == 2:

                                print('ENTER NOW\n7\t8\t9\t* 3\n4\t5\t6\t- 2\n1\t2\t3\t+ 1\n0\t\t.\t/ 4\n')

                                a2 = []

                                for i in range(1):
                                    ap12 = int(input('enter -'))
                                    a2.append(ap12)

                                    lock2 = sta
                                    for i in a2:
                                        lock2 -= i
                                        print(lock2)

                                        clear_2 = input('C/A')
                                        while True:
                                            if clear_2.lower() == 'c':
                                                self.cleare_screen()

                                            else:
                                                self.tow_for_suptraction(lock2)



                            # THIS MULTIPLICATION SUB
                            elif set == 3:

                                print('ENTER NOW\n7\t8\t9\t* 3\n4\t5\t6\t- 2\n1\t2\t3\t+ 1\n0\t\t.\t/ 4\n')

                                a3 = []

                                for i in range(1):
                                    ap3 = int(input('enter'))
                                    a3.append(ap3)

                                    lock3 = sta
                                    for i in a3:
                                        lock3 *= i
                                        print(lock3)

                                        clear_3 = input('C/A')
                                        while True:
                                            if clear_3.lower() == 'c':
                                                self.cleare_screen()

                                            else:
                                                self.three_for_muliplication(lock3)



                            # THIS DIVISION SUB
                            elif set == 4:

                                print('ENTER NOW\n7\t8\t9\t* 3\n4\t5\t6\t- 2\n1\t2\t3\t+ 1\n0\t\t.\t/ 4\n')

                                a4 = []

                                for i in range(1):
                                    ap4 = int(input('enter'))
                                    a4.append(ap4)

                                lock4 = sta
                                for i in a4:
                                    if i != 0:
                                        lock4 /= i
                                        print(lock4)

                                        clear_4 = input('C/A')
                                        while True:
                                            if clear_4.lower() == 'c':
                                                self.cleare_screen()

                                            else:
                                                self.four_for_division(lock4)



                            else:
                                print('')

        def one_for_addition(self, lock):

            selection_1 = int(input('SELECTION'))  # SYMBEL SELECTION

            selection_clear_11 = input('C/A')
            for i in itertools.count():

                if selection_clear_11.lower() == 'c':
                    self.cleare_screen()

                else:

                    if selection_1 == 1:

                        a11 = []

                        for i in range(1):
                            ap11 = int(input('enter +'))
                            a11.append(ap11)

                            pri = pri if 'pri' in locals() else lock
                            for i in a11:
                                pri += i


                    elif selection_1 == 2:

                        a12 = []

                        for i in range(1):
                            ap12 = int(input('enter'))
                            a12.append(ap12)

                            pri = pri if 'pri' in locals() else lock
                            for i in a12:
                                pri -= i


                    elif selection_1 == 3:

                        a13 = []

                        for i in range(1):
                            ap13 = int(input('enter'))
                            a13.append(ap13)

                            pri = pri if 'pri' in locals() else lock
                            for i in a13:
                                pri *= i


                    elif selection_1 == 4:

                        a14 = []

                        for i in range(1):
                            ap14 = int(input('enter'))
                            a14.append(ap14)

                            pri = pri if 'pri' in locals() else lock
                            for i in a14:
                                if i != 0:
                                    pri /= i

                    self.printing(pri)

        def tow_for_suptraction(self, lock2):

            set_2_selection = int(input('SELECTION'))

            selection_clear_21 = input('C/A')
            while True:
                if selection_clear_21.lower() == 'c':
                    self.cleare_screen()

                else:

                    if set_2_selection == 1:

                        ap2 = []

                        for i in range(1):
                            inp1 = int(input('enter'))
                            ap2.append(inp1)

                            pri0 = pri0 if 'pri0' in locals() else lock2
                            for i in ap2:
                                pri0 += i


                    elif set_2_selection == 2:

                        ap3 = []

                        for i in range(1):
                            inp2 = int(input('enter'))
                            ap3.append(inp2)

                            pri0 = pri0 if 'pri0' in locals() else lock2
                            for i in ap3:
                                pri0 -= i


                    elif set_2_selection == 3:

                        ap4 = []

                        for i in range(1):
                            inp3 = int(input('enter'))
                            ap4.append(inp3)

                            pri0 = pri0 if 'pri0' in locals() else lock2
                            for i in ap4:
                                pri0 *= i


                    elif set_2_selection == 4:

                        ap0 = []

                        for i in range(1):
                            inp4 = int(input('enter'))
                            ap0.append(inp4)

                            pri0 = pri0 if 'pri0' in locals() else lock2
                            for i in ap0:
                                if i != 0:
                                    pri0 /= i

                    self.printign_2(pri0)

        def three_for_muliplication(self, lock3):

            set3_selection = int(input('SELECTION'))

            selection_clear_31 = input('C/A')
            while True:
                if selection_clear_31.lower() == 'c':
                    self.cleare_screen()

                else:

                    if set3_selection == 1:

                        a13 = []

                        for i in range(1):
                            ap31 = int(input('enter'))
                            a13.append(ap31)

                        pri9 = pri9 if 'pri9' in locals() else lock3
                        for i in a13:
                            pri9 += i


                    elif set3_selection == 2:

                        a23 = []

                        for i in range(1):
                            ap32 = int(input('enter'))
                            a23.append(ap32)

                            pri9 = pri9 if 'pri9' in locals() else lock3
                            for i in a23:
                                pri9 -= i


                    elif set3_selection == 3:

                        a33 = []

                        for i in range(1):
                            ap33 = int(input('enter'))
                            a33.append(ap33)

                            pri9 = pri9 if 'pri9' in locals() else lock3
                            for i in a33:
                                pri9 *= i


                    elif set3_selection == 4:

                        a34 = []

                        for i in range(1):
                            ap34 = int(input('print'))
                            a34.append(ap34)

                            pri9 = pri9 if 'pri9' in locals() else lock3
                            for i in a34:
                                if i != 0:
                                    pri9 /= i

                    self.set3_printing(pri9)

        def four_for_division(self, lock4):

            set4_selection = int(input('SELECTION'))

            selection_clear_41 = input('C/A')
            while True:
                if selection_clear_41.lower() == 'c':
                    self.cleare_screen()

                else:

                    if set4_selection == 1:

                        a41 = []

                        for i in range(1):
                            ap41 = int(input('enter'))
                            a41.append(ap41)

                            pri8 = pri8 if 'pri8' in locals() else lock4
                            for i in a41:
                                pri8 += i


                    elif set4_selection == 2:

                        a42 = []

                        for i in range(1):
                            ap42 = int(input('enter'))
                            a42.append(ap42)

                            pri8 = pri8 if 'pri8' in locals() else lock4
                            for i in a42:
                                pri8 -= i


                    elif set4_selection == 3:

                        a43 = []

                        for i in range(1):
                            ap43 = int(input('enter'))
                            a43.append(ap43)

                            pri8 = pri8 if 'pri8' in locals() else lock4
                            for i in a43:
                                pri8 *= i

                    elif set4_selection == 4:

                        a44 = []

                        for i in range(1):
                            ap44 = int(input('enter'))
                            a44.append(ap44)

                            pri8 = pri8 if 'pri8' in locals() else lock4
                            for i in a44:
                                if i != 0:
                                    pri8 /= i

                    self.set4_print(pri8)

        def printing(self, result):
            print('=', result)

            clear_last1 = input('C/A')
            for i in itertools.count():
                if clear_last1.lower() == 'c':
                    self.cleare_screen()
                    break
                elif clear_last1.lower() == 'a':
                    self.one_for_addition(result)
                    break
                else:
                    print('')

        def printign_2(self, result_2):
            print('=', result_2)

            clear_last2 = input('a')
            while True:
                if clear_last2.lower() == 'c':
                    self.cleare_screen()

                elif clear_last2.lower() == 'a':
                    self.tow_for_suptraction(result_2)

                else:
                    print('')

        def set3_printing(self, result3):
            print(result3)

            clear_last3 = input('C/A')
            while True:
                if clear_last3.lower() == 'c':
                    self.cleare_screen()

                elif clear_last3.lower() == 'a':
                    self.three_for_muliplication(result3)

                else:
                    print('')

        def set4_print(self, result4):
            print(result4)

            clear_last4 = input('C/A')
            while True:
                if clear_last4.lower() == 'c':
                    self.cleare_screen()

                elif clear_last4.lower() == 'a':
                    self.four_for_division(result4)

                else:
                    print('')


    a2 = the_main()

    a2.start()

    a1 = the_main()
    a1.one1()