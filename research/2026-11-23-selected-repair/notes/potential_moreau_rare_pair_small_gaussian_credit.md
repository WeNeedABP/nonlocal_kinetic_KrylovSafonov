# The complementary rare-sheet credit already appears at the smaller Gaussian scale

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **RGCQ37**.
Status: proved positive STATIC two-slot calibration for QSE's proposed
stronger receiving reserve. This does not prove the general comparison
or an actual native-history theorem.

## 1. Exact family and the scale being tested

Use MRS37,
`potential_moreau_rare_sheet_and_complementary_credit.md`,
`63f163affbac696f8a199e5fdafab0bc5359dc3a`, Sections 2-3 and 6.
The observer is Gamma=p I, the unit physical direction is L, and the
fixed displacement a has nonzero parallel and transverse components.
Write delta=a.L>0, after reversing L if necessary, and D=exp(-|a|^2/2).
Let

    k=p^(-gamma), 0<gamma<1, epsilon=1/k,
    mu=epsilon delta_0+(1-epsilon)delta_a.

Now retain BOTH native-type slots: v_0=1 on the rare sheet, v_1=1
on the common sheet, and the other slot vanishes on each. Their
physical plateaus have a fixed radius R>=2, with smooth true zero
collars outside 2R. The field need not be an exact original native
cap. Its full receiving values are kept.

At the prior atoms the optimized source amplitudes are

    s_0=k epsilon/(A_0+k epsilon) ->1/(1+D),
    s_1=k(1-epsilon)/(A_1+k(1-epsilon)) ->1,
    A_0->D, A_1->1.

In particular `k(1-s_1)->1`. The complete QSE copy Fisher satisfies

    p V_Q ->delta^2 D/(1+D)^2.                        (C1)

For the first slot this is MRS S5. For the second slot the same
calculation gives a contribution bounded by C epsilon after
multiplication by p, which tends to zero.

The candidate smaller Gaussian receiving mark is

    W=T/sqrt(k),      T~N(0,b), b>0 fixed.            (C2)

Since kappa^2=1/p, its variance is exactly b/(p k kappa^2). The
claim below concerns the whole symmetric Gaussian expectation,
including its true tail beyond the native plateau.

## 2. Exact common-slot backprojection bounds

For the common color, at a common-sheet receiver a+hL write

    B_1(a+hL)=s_1^(2-m) F_p(h), m=2/p,
    H_p(h)=(epsilon/(1-epsilon))^(1-p)
              exp[-(1-p)delta h/p-(1-p)|a|^2/2].

The elementary inequalities for the concave power 1-p give

    max(1,H_p(h))<=F_p(h)<=1+H_p(h).                  (C3)

This is a direct Gaussian exponential-moment calculation for the
literal old negative-power test, not a local Taylor approximation.
For every fixed T<0, at h=T/sqrt(k),

    log F_p(h)=log H_p(h)+o(1),
    [sqrt(k)/(m-1)]log F_p(h) ->-delta T/2.           (C4)

The reason is `1/(p sqrt(k))>>log k` and
`p sqrt(k)log k->0`. For every fixed T>0, H_p(h) tends to zero,
and F_p(h) tends to one. These statements are uniform on compact
T intervals separated from zero.

Let s_h be the actual canonical source at the common receiver,
inside its native plateau. It is determined by

    s_h+(B_1(a+hL)/k)s_h^(m-1)=1.                    (C5)

MRS's implicit derivative estimate gives `|s_h-s_1|<=C|h|` locally,
with constants independent of p,k. For T<0, C3 and
`B_1 s_h^(m-1)<=k` first imply

    liminf sqrt(k)(1-s_h)>=-delta T/2>0.

Thus the remaining logarithm in the exact equation

    (m-1)log(s_h/s_1)
           =log[k(1-s_h)/s_1]-log F_p(h)

is O(log k). Its contribution after multiplication by
sqrt(k)/(m-1) vanishes. Using C4 and
`sqrt(k)(1-s_1)->0` therefore proves

    sqrt(k)(1-s_(T/sqrt(k))) ->(-delta T)_+/2.        (C6)

For T>0 the same result follows from F_p(h)->1 and
`F_p(0)=1+O(epsilon)`: implicit differentiation with respect to
log B bounds the change of s by C p times the change of log F,
which is O(p epsilon) here. No claim is made at the single value
T=0, which is irrelevant to the Gaussian integral.

## 3. The literal incoming penalty and domination

The common-slot matched raw test is

    Psi_1=c[(1-p)J_1+p k s_h(1-s_h)+k(1-s_h)^2].

Under C2, the old and receiving base terms differ by O(|W|), since
R_1^p and its Gaussian backprojection have a uniform first derivative.
The term p k s_h(1-s_h) tends to zero in expectation:
`1-s_h<=C/k+C|W|` on the plateau, so its bound is
`C[p+p sqrt(k)|T|]`. The old penalty k(1-s_1)^2 also tends to zero.
By C6 the remaining receiving penalty has the pointwise limit

    k(1-s_h)^2 ->delta^2 T_-^2/4.                    (C7)

Domination is honest on the whole Gaussian line. On the plateau,
the uniform Lipschitz estimate gives
`k(1-s_h)^2<=C(1+T^2)`. Outside it, the global matched test is at
most Ck and `|T|>=R sqrt(k)`, so k<=T^2/R^2. The Gaussian tail
there is retained, not removed. These bounds also dominate the
pC term for small p. Thus dominated convergence applies.

At the rare atom, its prior mass epsilon cancels the raw derivative
factor k; the entire mean change under W is O(E|W|), tending to zero.
At the common atom the other slot is only a bounded base test and
also changes by O(E|W|). The native material-price subtraction in
the physical completion is zero on both plateaus. Its true tail
outside R has a Gaussian integral tending to zero even after the
largest price factor k. Therefore the FULL two-slot Gaussian
physical completion has the exact limit

    E_W int P_Q(z,LW)mu(dz) ->delta^2 b/8.             (C8)

This includes the original optimized source responses and both
slots. It is not an isolated lower bound for a discarded raw term.
For a constant physical coefficient a_floor, multiply C8 by that
coefficient. For variable bounded rows an exact limit requires
tracking the rows; the positive common receiving term still has
its original positive-floor lower bound, while the other terms
above tend to zero in absolute integral.

The Gaussian native-energy payment also tends to zero, because the
original features are constant on the plateaus and every remaining
receiving mark lies in a Gaussian tail of size exp(-c k R^2).

## 4. Comparison with the proposed Fisher scale

By C1 and C8,

    lim [Gaussian physical completion]/[kappa^(-2)V_Q]
                        =b(1+D)^2/(8D)>=b/2.         (C9)

Thus this high-chi rare-sheet family SUPPORTS the stronger Gaussian
reserve at variance b/(p k kappa^2), rather than refuting it. The
high response ratio on the rare source is offset by the actual
common complementary slot. A proof examining only the rare source
would miss this resource.

This does not remove the general high-chi problem. Arbitrary priors
need not have the exact two-sheet likelihood formula C3, and a
conditional Gaussian posterior pair is not an independently evolving
history. A general proof must derive a corresponding complementary
receiving comparison with its actual weights, or retain the full
stable multiscale allocation. The present theorem establishes only
this declared fixed-configuration, moving-p static calibration.
