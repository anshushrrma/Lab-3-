def display(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}:{value}")

d={'name':'Ram','Age':10,'Grade':12}
display(name="Anshu", Age=19, College="Pulchowk Campus")

