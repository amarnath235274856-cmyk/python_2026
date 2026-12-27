# sets and its methods
sample={}
print(sample)
print(type(sample))

sample_1=set()
print(sample_1)
print(type(sample_1))

sample_2={1:"amar",2:"sairam",3:"hemu",4:"anand"}
print(sample_2)
print(type(sample_2))

# set methods
# add
set={"amar","sairam","hemu","anand"}
set.add("kiran")
print(set)

# clear
set={"amar","sairam","hemu","anand"}
set.clear()
print(set)

# remove
set={"amar","sairam","hemu","anand"}
set.remove("amar")
print(set)

# update
set={"amar","sairam","hemu","anand"}
set_1={"sapndana"}
set.update(set)
print(set_1)

# pop
set={"amar","sairam","hemu","anand"}
result=set.pop()
print(set)
print(result)

# copy
set={"amar","sairam","hemu","anand"}
set.copy()
print(set)
set.add("spandana")
print(set)
print(type(set))


# union 
set_1={1,2,3,4}
set_2={4,5,6}
result=set_2.union(set_1)
print(result)

# intersection
set_1={1,2,3,4}
set_2={4,5,6}
result=set_2.intersection(set_1)
print(result)

# symmetric diffence
set_1={1,2,3,4}
set_2={4,5,6}
result=set_2.symmetric_difference(set_1)
print(result)

# difference
set_1={1,2,3,4}
set_2={4,5,6}
result=set_1.difference(set_2)
print(result)

# disjoint
set_1={1,2,3}
set_2={4,5,6,2}
result=set_1.isdisjoint(set_2)
print(result)

# subset
set_1={1,2,3}
set_2={1,2,3,4}
result=set_1.issubset(set_2)
print(result)

# superset
set_1={1,2,3}
set_2={1,2,3,4}
result=set_1.issuperset(set_2)
print(result)


# frozenset
set={1,2,3,4,5,6,7,8,9,10}
print(set)
result=frozenset(set)
# result.add(11)
print(result)