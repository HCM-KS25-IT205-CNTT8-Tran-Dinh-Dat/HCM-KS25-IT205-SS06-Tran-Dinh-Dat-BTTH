pass_word_temp = 123456

while:
    pass_word = input("Nhập mật khẩu:")
        if pass_word == pass_word_temp:
            print("Đăng nhập thành công!")
        elif pass_word != pass_word_temp:
            print("Mật khẩu sai,vui lòng nhập lại!")
        else pass_word > 3:
        print("Tài khoản đã bị khoá")
        break
