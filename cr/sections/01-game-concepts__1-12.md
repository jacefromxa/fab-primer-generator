---
id: "1.12"
section_title: "1.12 Numbers and Symbols"
chapter: "01-game-concepts"
chapter_title: "1 Game Concepts"
rule_count: 20
---

# 1.12 Numbers and Symbols

> Chapter: 1 Game Concepts


## 1.12 Numbers and Symbols

**1.12.1** Numbers are always integers.

**1.12.1a** If a rule or effect would calculate a fractional number and does not specify to round up or down, the number is rounded towards zero.
Example: An effect that would calculate the number 3.5 would be rounded down to 3, but the number -3.5 would be rounded up to -3.

**1.12.1b** If a rule or effect requires a player to choose a number, the number selected must be a non-negative integer - zero and above. If it requires the player to choose "up to" a number, the number selected must be between zero and the specified number, inclusive.

**1.12.2** The letter X is used to represent a value that starts undefined and is defined later by a rule or effect.

**1.12.2a** If an object has a property with the value X, and the value of X undefined, the object is still considered to have that property and the value of X is evaluated to be zero.

**1.12.2b** If an object has a property with the value X, and the value of X is defined, it remains defined until the object ceases to exist.

**1.12.2c** If there are two or more undefined values in the same context, the letters Y and Z may also be used to represent those undefined values.

**1.12.3** The asterisk symbol (*) is used to represent a value that is defined by a meta-static ability or continuous effect.

**1.12.3a** If * is undefined, the object is still considered to have that property and the value of * is evaluated to be zero.
Example: Mutated Mass has an ability that defines its power and defense as double the total number of distinct costs of cards in the pitch zone. Outside of a game, this ability cannot be used to define the power and defense, so they are instead evaluated to be zero.

**1.12.3b** If meta-static ability can be used to define the value of *, then it is evaluated according to the ability. Otherwise, if an effect defines the value of *, it is evaluated according to the effect.
Example: Arakni, Marionette has the text "… you become a random Agent of Chaos." All Agent of Chaos cards have a life property with a value of *. The become/copy effect defines the defines the value of * as the same as the printed life value of Arakni, Marionette.

**1.12.4** Symbols are typically used to represent the value of specified properties.[2]

**1.12.4a** The defense symbol is {d} and represents a defense value.

**1.12.4b** The intellect symbol is {i} and represents an intellect value.

**1.12.4c** The life symbol is {h} and represents a life value.

**1.12.4d** The power symbol is {p} and represents a power value. It is also used to refer to physical damage.[8.5.3b]

**1.12.4e** The resource symbol is {r} and represents a resource value.

**1.12.4f** The chi symbol is {c} and represents a chi value.

**1.12.4g** The tap symbol is {t} and represents the tap effect.[8.5.55]

**1.12.4h** The untap symbol is {u} and represents a untap effect.[8.5.56]

