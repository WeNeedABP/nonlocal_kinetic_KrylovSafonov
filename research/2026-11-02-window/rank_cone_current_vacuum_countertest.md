# A bounded current in a fixed cone can have positive source on its vacuum

Date: 2026-11-02. Author: /root/rank_source.
Status: geometric countertest, not an admissible kinetic law.

The matching-frame negative hinge in MEC has K_1>=0 and K_2<=0.
After a rotation, it is therefore a positive-time current with speed
at most one. The following construction shows that this sign property,
even with a bounded current and bounded positive source, does not by
itself make divergence local on the zero set. Actual source/graph
compatibility must still enter.

## CCV1. Two singular measures with an exactly uniform sum

Let independent fair binary digits epsilon_n and delta_n define

    A=sum_(n>=1) epsilon_n 2^(-(2n-1)),
    B=sum_(n>=1) delta_n   2^(-2n).

Their laws nu_1 and nu_2 are nonatomic singular probability measures.
Their supports K_1 and K_2 are the base-four Cantor sets with digits
{0,2} and {0,1}, respectively. Their endpoints are 0,2/3 and 0,1/3.
Since their binary digit positions are complementary, A+B has the
uniform law on [0,1]. Thus

    nu_1 * nu_2 = 1_[0,1] dh.                       (CCV1)

Let N_i be the continuous distribution function of nu_i on its
support interval [0,l_i], and put

    T_i(s)=s+N_i(s),       F_i=T_i^(-1).

The map T_i is a strictly increasing continuous bijection from
[0,l_i] to [0,l_i+1]. Its inverse F_i is strictly increasing and
1-Lipschitz. Set E_i=T_i(K_i). Every complementary interval of K_i
is translated by T_i without changing its length. Consequently
|E_i|=1 and, as measures,

    (F_i)_#(1_(E_i) dx)=nu_i.                       (CCV2)

For example, the interval identity behind CCV2 is
|E_i intersect [0,T_i(s)]|=N_i(s). The one-dimensional area formula
also gives F_i'=0 almost everywhere on E_i, because F_i(E_i)=K_i
has measure zero.

## CCV2. A monotone Lipschitz Hamiltonian with nonlocal critical source

On the rectangle O=(0,l_1+1) times (0,l_2+1), define

    f(x,y)=F_1(x)+F_2(y),      E=E_1 times E_2.

Then f is Lipschitz and strictly increasing in each coordinate,
grad f=0 almost everywhere on E, |E|=1, and CCV1--2 give

    f_#(1_E dxdy)=1_[0,1] dh.                       (CCV3)

Every interior nonempty level of f is a continuous strictly decreasing
graph, hence one rectifiable arc. Orient it from upper left to lower
right. For almost every h, ordinary coarea identifies its unit tangent
off the critical set with

    tau_h=(F_2'(y),-F_1'(x))/|grad f|.

The critical part of the arc has zero arclength for almost every h,
again by coarea, although it carries the conditional source below.

Disintegrate the finite positive measure 1_E dxdy against f. By CCV3
its conditional measures q_h are probability measures for almost every
h in (0,1), supported on that level arc. Along the oriented arc let
theta_h be the cumulative q_h mass up to the current point. Values at
atoms and at critical points do not affect the ordinary field. A
measurable version is obtained by the condition x'<=x in this
cumulative integral; x is strictly increasing along each arc. Thus
0<=theta<=1, and the arcwise distributional derivative of theta is
exactly q_h.

Define the ordinary bounded vector field

    B=theta (F_2'(y),-F_1'(x)).                      (CCV4)

It lies in the fixed quadrant B_1>=0, B_2<=0 and vanishes almost
everywhere on E. For a smooth compactly supported test phi in O,
coarea and one-dimensional BV integration by parts on the level arcs
give

    integral_O B dot grad phi dxdy
      =integral_0^1 integral_(level h) theta_h d_s phi ds dh
      =-integral_0^1 integral phi dq_h dh
      =-integral_E phi dxdy.

There are no endpoint terms because phi is compactly supported in O.
Therefore

    div B=1_E dxdy,        B=0 almost everywhere on E. (CCV5)

This is a bounded, positive source carried entirely by the vacuum of
a bounded current in one fixed cone. Under the linear coordinates
tau=x-y, xi=x+y, the current satisfies B_tau>=0 and
|B_xi|<=B_tau, so even a bounded forward propagation speed does not
repair the locality claim.

## CCV3. What the countertest does and does not rule out

The construction is a direct level-disintegration instance of the
strong-divergence-locality obstruction in Alberti--Bianchini--Crippa,
Proposition 6.6. It includes a positive source and a single fixed
current cone, qualifications not supplied merely by citing an
unrestricted vector-field counterexample.

It does not realize the full Airy Hessian inclusion, the entire family
of PPA pressure-pair entropies, an actual kinetic martingale, or an
increment-even stable jump source. It therefore parks only the
shortcut 'positive bounded-speed hinge current implies source zero
on its vacuum'. It does not contradict a source-sensitive closure
using the additional actual-law structure.

Primary comparison checked on 2026-11-02:

- G. Alberti, S. Bianchini and G. Crippa, *A uniqueness result for the
  continuity equation in two dimensions*, JEMS 16 (2014), 201--234,
  Proposition 6.6 and its levelwise proof, PDF pp. 29--31:
  https://ems.press/content/serial-article-files/31940
- Their *Structure of level sets and Sard-type properties of Lipschitz
  maps*, Ann. Sc. Norm. Super. Pisa (2013), Section 5, gives a related
  explicit bounded-divergence construction:
  https://cvgmt.sns.it/media/doc/paper/1475/abc-LipSard-final.pdf

The digit convolution and the fixed-cone construction above were
derived here; they are not attributed as statements of those papers.
