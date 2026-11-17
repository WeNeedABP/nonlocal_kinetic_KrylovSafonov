# Sublinear homogeneous concavity forces singular axis slopes

Date: 2026-11-17 UTC. Author: `/root/material_time`.
Identifier: **AXP28**, version 1.
Status: complete elementary lemma and fixed-padding diagnostic;
independent audit requested. No restriction on nonhomogeneous reference
functionals is claimed.

## 1. Exact lemma

Let 0<p<1. Suppose F is a nonnegative, finite, concave function on
[0,infinity)^2, continuous up to the axes, positively homogeneous of
degree p, and

    F(0,y)=F(x,0)=0       for x,y>=0.

If F is not identically zero, then F(1,1)>0 and, for 0<t<=1,

    F(t,1)>=F(1,1)t^p,
    F(1,t)>=F(1,1)t^p.                                (AXP1)

Consequently both inward one-sided axis derivatives are infinite:

    lim_(t down to 0) F(t,1)/t
      =lim_(t down to 0) F(1,t)/t=+infinity.           (AXP2)

By homogeneity the same statement holds at every nonzero point of
either axis. In particular a nontrivial F satisfying these hypotheses
cannot have a bounded first variation on the closed binary simplex.

### Proof

Every finite, nonnegative concave function on the whole positive cone
is nondecreasing in each coordinate. To see this, fix the other
coordinate. If its one-dimensional restriction decreased between two
points, concavity would bound all later secant slopes by that negative
slope, forcing the restriction to become negative at a sufficiently
large argument. This contradicts nonnegativity.

Thus F(t,1)>=F(t,t)=t^p F(1,1) for t<=1, and similarly in the other
coordinate. If F is nonzero somewhere, coordinate monotonicity and
homogeneity imply F(1,1)>0. Dividing AXP1 by t and using p<1 proves
AXP2. The limits also exist in the extended sense because concavity
and the zero boundary value make F(t,1)/t nonincreasing as t increases.

The exponent p in AXP1 is sharp for this statement: the nonnegative
concave function min(x,y)^p has exactly that growth near each open
axis. The proof of its concavity is composition of the concave
function min(x,y) with the increasing concave function r^p.

## 2. Fixed padding followed by pure-color baseline subtraction

For epsilon>0 set A=epsilon(1+epsilon), P=x+y, and define

    F_epsilon(x,y)
       =[(x+epsilon P)(y+epsilon P)]^(p/2)
                                 -A^(p/2)P^p
       =[A P^2+xy]^(p/2)-A^(p/2)P^p.                (AXP3)

This function is nonnegative, homogeneous of degree p, and vanishes
on both axes. It is smooth near every nonzero axis point. The inward
derivative at (0,y), y>0, is finite and strictly positive:

    partial_x F_epsilon(0,y)
       =C_epsilon y^(p-1),
    C_epsilon=(p/2) A^(p/2-1)>0.                    (AXP4)

It follows at once from AXP2 that F_epsilon is not concave.

For a direct local verification, write t=x/y and
F_epsilon(x,y)=y^p Phi_epsilon(t). Near t=0,

    Phi_epsilon(t)=C_epsilon t+O(t^2).

Differentiating this smooth expansion gives

    partial_yy F_epsilon(x,y)
      =C_epsilon(p-1)(p-2)x y^(p-3)
                                      +O(x^2 y^(p-4)).          (AXP5)

For every fixed y>0, the leading coefficient is positive when 0<p<1.
Therefore the Hessian has a positive coordinate entry at all
sufficiently small positive x/y. Also
partial_y F_epsilon(x,y) has leading term
C_epsilon(p-1)x y^(p-2)<0, violating the coordinate monotonicity
required of a nonnegative concave function on the whole cone.

## 3. Exact relevance and limits

The subtraction in AXP3 is a tempting way to retain a fixed positive
padding while making an overlap functional vanish at pure colors.
It does achieve bounded axis variations, but it removes the concavity
needed for the sublinear current/Jensen argument. Taking epsilon
small does not repair the sign; it only moves the relevant scale.

This does not rule out a nonhomogeneous probability-reference
functional, an additional correction with its own paid current, a
degree-one entropy, or a signed functional whose positivity is
proved by some other mechanism. It also does not assert that every
current proof must use concavity. It rules out only the stated attempt
to keep all four properties simultaneously: nonnegativity, global
concavity, degree p<1 homogeneity, and finite inward slopes at
vanishing pure-color axes.
