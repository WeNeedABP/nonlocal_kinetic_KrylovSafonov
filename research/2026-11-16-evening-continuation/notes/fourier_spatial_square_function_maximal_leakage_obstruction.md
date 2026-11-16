# A spatial square function does not preserve the near-one history factor

Date: 2026-11-16 UTC. Author: /root/fourier_contrast.
Identifier: **SML26**, version 1.
Status: exact one-clock calibration; independent audit requested.

FHR26 has a near-one fractional seminorm at EACH spatial frequency.
This note tests a concrete proposed spatial coupling of that norm:
put an ell^p norm, including the square function or supremum, inside
the integral over retained histories. The exact first stable clock
already produces a factor strictly above one, independent of the
fractional order. Thus this particular norm cannot close arbitrary
contrast by simply sending that order to zero.

The example uses the actual full stable frequency clock of the
positive Fourier representation. It is not a counterexample to a
spatial density theorem or to the original classical target.

## 1. Two modes and a natural vector-valued fractional norm

Fix 0<sigma<2, a0>0 and b=3/2. In dimension one take an even integer
N and the two spatial modes n_1=N, n_2=bN. They lie in the SAME
annulus N<=n<2N. The same construction embeds along one axis in any
dimension. Let I=[h,2h], h>0, and set

    F(t)=(1_I(t),1_I(t)).

For 1<=p<=infinity and 0<alpha<1, define the vector-valued seminorm

    D_(alpha,p)(F)=int int
                ||F(t)-F(u)||_(ell^p({1,2}))
                            |t-u|^(-1-alpha)dtdu.          (SML1)

Thus D_(alpha,p)(F)=2^(1/p) D_alpha(1_I), with the usual value
2^(1/infinity)=1. The same calibration also applies to the alternative
norm (sum_i D_alpha(F_i)^p)^(1/p), since the profiles here are identical.

Before the first interaction, the current velocity frequency at
backward age a is a n_i. Its FULL stable-clock/mark law is

    P_i(da,dw)=p_i(a,w)da nu_sigma(dw),
    p_i(a,w)=a0[1-cos((a n_i).w)]
             exp[-a0 |n_i|^sigma a^(1+sigma)/(1+sigma)].  (SML2)

Each P_i has mass one. Its waiting survival is

    P_i(a>A)=exp[-a0 |n_i|^sigma A^(1+sigma)/(1+sigma)].   (SML3)

The exact first-clock density is independent of the observation
parameter t. Retaining its data y=(a,w) splits the vector input into

    F_y(t)=(p_1(y),p_2(y))1_I(t).

Consequently the ratio of the integrated output seminorm to its input
is EXACTLY

    C_p(P_1,P_2)
      =2^(-1/p) int (p_1(y)^p+p_2(y)^p)^(1/p)dm(y),      (SML4)

with C_infinity=int max(p_1,p_2). This ratio has no dependence on
alpha. It is a genuine vector-valued square-function test at p=2,
not only a failure caused by taking a scalar supremum afterward.

## 2. A structural lower bound on the clock information

Choose

    A_N=[(1+sigma)/(a0 N^sigma)]^(1/(1+sigma)).

For E={a>A_N}, SML3 gives

    u:=P_1(E)=exp(-1),
    v:=P_2(E)=exp(-b^sigma),
    delta_sigma=u-v>0.                                  (SML5)

Total variation can only decrease under projection to waiting age or
coarsening to the event E. Thus

    C_infinity=1+(1/2)||P_1-P_2||_TV,L1
                    >=1+delta_sigma.                    (SML6)

For finite p>1, integrate separately over E and its complement and
use the convexity of the ell^p norm. This gives the explicit lower bound

    C_p >= c_(p,sigma)
      :=2^(-1/p) [ (u^p+v^p)^(1/p)
                    +((1-u)^p+(1-v)^p)^(1/p) ] >1.     (SML7)

Strictness follows from strict convexity and u!=v: the two vectors
(u,v) and (1-u,1-v) are not positively collinear. At p=1, C_1=1
exactly by conservation of both probability masses. The normalized
power means in SML4 increase with p, and dominated convergence gives

    lim_(p->infinity) C_p=C_infinity>=1+delta_sigma.       (SML8)

Therefore an L1-in-history/ell^p-in-spatial-frequency history norm
does NOT have a transition norm tending to one as p tends to infinity.
Every fixed p>1 also has a non-small loss as alpha tends to zero.
The endpoint whose clock norm equals one is p=1, which retains the
entire spatial counting mass.

## 3. Realization in the same positive Fourier process

Take the FHR outgoing-phase row with one fixed, even nonzero phase label,
for example

    q(t,x,v,w)=a0-kappa cos(x-tv),  0<kappa<a0.            (SML9)

All physical marks have this one bounded Fourier label. This is a
full-activity FMP1 row, so the inherited FMP-A theorem supplies its
unique actual conservative law. The first positive frequency clock is
exactly SML2. An event is retained with probability rho=kappa/a0 and
its sign is chosen fairly. Adding that sign to the data multiplies each
p_i by one half on each of two data copies, and their sum leaves C_p
unchanged. The retained-interaction norm is therefore rho C_p.

After a fixed sign, both spatial frequency indices are translated by
the same phase frequency. Any translation-invariant spatial ell^p or
supremum norm has the same value. Thus the example also applies if the
norm indexes the updated spatial frequencies rather than the initial
ones. The chosen phase is nonzero, so the obstruction is not removed
merely by absorbing a zero Fourier coefficient into the baseline.

For contrast ratios rho>1/c_(p,sigma), the retained first transition
already has norm greater than one, independently of alpha. All of these
are fixed strict ellipticity ratios. Sending alpha to zero in FHR14
cannot make this proposed spatially coupled resolvent contract at such
a ratio.

For comparison, the same algebraic calibration is present even with
the zero phase, when the physical row is the additive constant a0-kappa
and its actual spatial law has strong smoothing. The failure is thus a
failure of this recorded-history norm, not a physical obstruction by
itself.

## 4. The real horizon and finite physical perturbation activity

The calculation does not rely on hiding the true age condition a<t.
On the common data set a<h, it holds for EVERY t in I, so the finite-
horizon output there is still p_i(y)1_I(t). Its seminorm alone gives
a lower bound on the full nonnegative history integral. Since

    P_i(a>=h)<=exp[-c_h N^sigma],

removing a>=h changes C_p by at most a constant times this vanishing
tail. In particular for large N the strict gap in SML7 remains.

It can also be realized with a finite physical perturbation support,
while keeping the full baseline outside that support. Choose an even
annulus B={delta<|w|<R}. For the two fixed probability laws P_i,

    P_i(w not in B)->0

as delta decreases to zero and R increases to infinity. Restricting the
interaction to B changes SML4 by at most
P_1(B^c)+P_2(B^c), up to its harmless normalization. Choose B large
enough in this sense to preserve, say, half the strict gap. The physical
row is now

    q_B(t,x,v,w)=a0-kappa 1_B(w)cos(x-tv),                (SML10)

an actual finite-intensity perturbation of the complete stable baseline.
Its other small and large physical marks are still present with a0;
the physical process itself has not been truncated. For each chosen N,
the same fixed a0,kappa bounds apply.

This verifies the obstruction both at the true finite horizon and
inside the finite-band proper class used by FHR/ACF, as well as in
the inherited full-activity class.

## 5. Exact conclusion for the spatial summation problem

FHR14's scalar near-one bound is sound because its input frequency is
fixed while its probability channel is split. A spatial square function
inside the HISTORY integral distinguishes different clock distributions
and pays the strict factor SML7. A supremum pays maximal leakage SML6.
That factor exists before any elaborate routing, scale permutation,
conditional density or terminal localization.

This rules out a direct proof of arbitrary-contrast column summation
using only the near-one scalar bound plus one of the norms SML1--4.
It does not rule out a norm that coarsens irrelevant clock information,
uses spatial-frequency conservation before disintegration, couples the
true histories in another way, or exploits an additional determinant
or cancellation identity. Nor does it refute an actual all-contrast
spatial density theorem. Those remain separate mathematical questions.

Sources: the exact first clock is FHR26 FHR7 at eta=0,H=n, with v1
blob `25e41ea8f0be6185da6a0e23cf4d4edb15ab789b` and audit
`ca0380dc4b2849c4355430df143126cb08e54f4e`. The full-activity original
law is FMP-A, blob `f61c863c3375a4b1fafcf8c65dceda872340ddc6`, audit
`0b02deaf61f031ad5797c7af79dff6864a9435e5`. The two-mode maximal-leakage
and finite-p calculations above are explicit in this note.
