---
id: "1.4"
section_title: "1.4 Attacks"
chapter: "01-game-concepts"
chapter_title: "1 Game Concepts"
rule_count: 20
---

# 1.4 Attacks

> Chapter: 1 Game Concepts


## 1.4 Attacks

**1.4.1** An attack is an object on the stack or combat chain that represents an act of combat. Attack-cards and attack-proxies are attacks. An attack-layer is not an attack, but a layer on the stack that can produce an attack on resolution.

**1.4.1a** The owner of an attack is the same as the owner of the card or activated ability that represents it.

**1.4.1b** The controller of an attack is the same as the controller of the object that represents it.

**1.4.2** An attack-card is a card with the subtype attack that is on the stack or that is attacking on the combat chain.

**1.4.2a** A card with the subtype attack is only considered an attack if it is on the stack or if it was put onto the combat chain as an attack. Otherwise, it is not considered an attack.

**1.4.3** An attack-proxy is a non-card object with the attack ability[8.3.1] that represents the attack of another object (attack-source).
Example: Bone Basher has the text, "Once per Turn Action -- {r}{r}: Attack" which is an activated ability that creates an attack-proxy. The attack-proxy is a representation of Bone Basher's attack.

**1.4.3a** An attack-proxy is a separate object that acts as an extension of its attack-source.[1.4.3b] It can only be referenced by effects using the object identity "attack",[1.2.2] but is considered to inherit the properties of its attack-source in addition to any existing properties it has, with the exception of the activated and resolution abilities of its attack-source. An attack-proxy is not a copy of its source and does not have a copy of its source's properties.
Example: Edge of Autumn is a two-handed Ninja sword weapon with 1{p} and has the text "Once per Turn Action -- {r}: Attack. Go again." When Edge of Autumn is activated to create an attack-proxy on the stack, the attack-proxy has the base ability 'go again' and inherits the 'Edge of Autumn' name, supertype Ninja, type weapon, subtypes (2H) and sword, and the 1{p} properties from its source.
Example: Burn Them All has a base 'go again' resolution ability and an attack ability gained from Reality Refractor. When Burn Them All is activated to create an attack-proxy on the stack, the attack-proxy does not have 'go again' because it does not inherit the resolution abilities from its source.
Example: Flail of Agony has the text 'When this hits, create a Runechant token." which is a triggered static ability. When Flail of Agony is activated to create an attack-proxy, and the attack-proxy hits, only one Runechant is created because there is only one copy of the triggered static ability.

**1.4.3b** An attack-source is an object that is represented by an attack-proxy.
Example: Cintari Sellsword has an attack-ability, that produces an attack-proxy when activated. This attack-proxy represents the attack-source, Cintari Sellsword, during combat.

**1.4.3c** An attack-proxy exists as long as its attack-source exists, and as long as the attack-source is on the same chain link (if the attack-proxy is on the combat chain). If an attack-proxy is on the stack and the attack-source ceases to exist, or an attack-proxy is on the combat chain and the attack-source is not on the same chain link, the attack-proxy ceases to exist. An attack-proxy is not dependent on its attack-source having the {p} property, or the ability that created the attack-proxy.
Example: If a player attacks with a weapon, they create an attack-proxy, and the attack-proxy and the weapon (the attack-source) move to chain link 1. If the player attacks again with the same weapon during the same combat chain, a second attack-proxy is created, that attack-proxy and the weapon (on chain link 1) move to chain link 2, and the first attack-proxy ceases to exist. Last known information is used for the first attack-proxy and chain link 1.
Example: Iris of Reality has the text "… Illusionist auras you control are weapons with 4 base {p} and "Once per Turn Action -- {r}{r}{r}: Attack. Go again"." If an Illusionist aura creates an attack-proxy with this ability, then Iris of Reality ceases to exist, the attack-proxy does not cease to exist.

**1.4.3d** Effects that apply to the attack-source do not directly apply to its attack-proxy. If an effect applies to an attack-source and modifies its properties, the modified properties of the object are inherited by the attack-proxy. Replacement effects that modify effects that apply to attacks do not modify effects that apply to the attack-source.
Example: Ironsong Determination has the text "Target weapon gets +1{p} and dominate until end of turn," which applies to a weapon, and is inherited by any attack-proxies of that weapon. A weapon with 3{p} would be modified to have 4{p}, and its attack-proxies would also have 4{p}.
Example: Fog Down has the text "Non-attack action cards lose and can't gain go again," and Limpit, Hop-a-long is an non-attack action card. If Limpit, Hop-a-long the attack-source, its attack-proxy would not lose go again or be prevented from gaining go again, because Fog Down's effect does not transitively apply to the attack-proxy, and the attack-proxy is neither a non-attack nor a card.
Example: Thrive has the text "If an attack would gain {p} this turn, instead it gains that much plus 1." If a player resolves Thrive, attacks with a weapon, then plays an instant card that increases the {p} of the weapon, Thrive's effect would not modify the increase in power to the attack because the effect modifies the weapon and does not specifically modify the attack-proxy of the weapon.

**1.4.3e** Effects that reference or apply specifically to an attack-proxy do not reference or apply to its attack-source.
Example: Sharpen Steel has the text "Your next weapon attack this turn gets +3{p}," which applies only to the attack-proxy created by a weapons abilities and then applies to the weapon as an attack on the combat chain; it does not continue to apply to the weapon when the weapon is no longer that specific attack on the combat chain.

**1.4.4** An attack-layer is a layer with a resolution ability that can generate the attack (with) effect[8.5.38]. An attack-layer is not an attack. Resolving the attack (with) effect can produce an attack.
Example: Emperor, Dracai of Aesir has the text "Action -- {r}{r}{r}: Search your deck for Command and Conquer, attack with it, then shuffle," which is an activated ability that creates an attack-layer. The attack-layer needs to resolve before the Command and Conquer is found and put on the combat chain as an attack.

**1.4.4a** Attack-targets[1.4.5] declared for the attack (with) effect of an attack-layer function as though they were attack-targets for an attack. Those targets become the attack-targets for the attack produced by that effect.[8.5.38]
Example: And Again… has the text "Attack with target sword…" When And Again… is played, the player declares the target of the attack (with) effect. When And Again… resolves, the attack-proxy produced by the attack (with) effect is put into the queue with that same attack-target.

**1.4.4b** An attack-layer is considered a separate object from the attack it produces. Effects apply to each separately and effects applied to the attack-layer do not transfer to the attack it produces.

**1.4.5** An attack-target is the target of an attack that is declared when the attack or attack-layer is put onto the stack. If a player plays, activates, or triggers an attack or attack-layer, the player must declare an attackable object controlled by an opponent as the attack-target.[5.1.4][6.6.6a]

**1.4.5a** An object is attackable if it is a living object,[2.5.1a] or if it is made attackable by an effect.
Example: The ability Spectra generates an effect that makes its source a legal target for an attack, despite it not being a living object.

**1.4.5b** An attack-target remains the target of the attack until the combat chain closes. The player does not have to declare the same target as a previous attack on the combat chain; declaring a different target to a previous attack does not close the combat chain.

**1.4.5c** If an effect modifies an attack to have multiple targets, all targets must be separate and legal to declare.

**1.4.6** An attack cannot be played or activated if a rule or effect would prevent the player from attacking with that card or ability.

