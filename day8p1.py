setA={"ANDROID","ASP.NET","ASP.NET MVC","C.NET","Java/Oracle","PHP/MY SQL","Python/MY SQL"}
setb={"Python/MY SQL","Magento/MY SQL"}
setA.update(setb)
# print(setA)
setA.remove('ANDROID')
sete={"saad1","saad2","saad3","saad"}
setf={"saad1","saad"}

#sete.symmetric_difference_update(setf)
#print(sete)                                                                                                      

#symmetric_difference() will return a new set

setg=sete.symmetric_difference(setf)
print(setg)
#print(setA)
setc=setA.intersection(setb)
#print(setc)


 #symentric difference between will keep only the elements that are not present in both set
#symmetric_difference_update()

setA.symmetric_difference_update(setb)
#print(setA)

#symmetric_difference() will return a new set

setd=setA.symmetric_difference(setb)
#print(setd)  


