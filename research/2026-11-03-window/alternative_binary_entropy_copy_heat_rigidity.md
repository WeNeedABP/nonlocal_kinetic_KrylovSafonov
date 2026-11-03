# Changing the binary entropy does not remove the large-copy boundary heat

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete auxiliary extension of LCA; independent audit requested.

This tests a concrete possible escape from the copied-current gate:
replace the quadratic binary perspective by another convex entropy,
or cancel several such entropies. Every nonaffine convex choice keeps
a strictly positive large-copy boundary heat for a spatially readable
nontrivial label. A fixed signed cancellation of that heat cancels the
same lower quantity. The statement concerns this specified entropy/
observation construction, not all possible information arguments.

## BHR1. Exact original law and admissible entropies

Use LCA's actual conservative full-row law, compact initial phase,
immutable binary I, and the EXACT reflected stable kinetic copy of
amplitude A>=1 and horizon h>0. Put m=E I in (0,1), and

    b_(A,t,h)=E[I | X_t+G_(A,h)^x].

Let Phi be finite, continuous and convex on [0,1], and C2 on some
neighborhood of the fixed m. This includes the quadratic entropy,
every positive power with exponent greater than one, and

    Phi(s)=s log s+(1-s)log(1-s),  with 0 log 0=0.

Define

    E_Phi,A(t,h)=E Phi(b_(A,t,h)),
    F_Phi,A=E_Phi,A-Phi(m),
    J_Phi(m)=(1-m)Phi(0)+m Phi(1)-Phi(m).           (BHR1)

Jensen and the endpoint chord give 0<=F_Phi,A<=J_Phi(m). The exact
prior identity E b=m is retained. A nonaffine convex Phi has
J_Phi(m)>0 for every m in (0,1): equality at an interior point of
the endpoint chord forces a convex function to be affine on the
whole interval.

## BHR2. The same large-amplitude flattening rate holds

The tangent-subtracted remainder

    Phi(s)-Phi(m)-Phi'(m)(s-m)

is nonnegative and bounded above by C_(Phi,m)(s-m)^2 on ALL of [0,1].
Near m this is Taylor's theorem; outside a fixed neighborhood its
denominator is bounded below and Phi is bounded. Thus

    0<=F_Phi,A(t,h)
            <=C_(Phi,m) Var(b_(A,t,h)).             (BHR2)

This avoids any need for bounded Phi' at the endpoints. Applying
LCA5--7 to the right side gives, uniformly over its original-law
class and every physical t,

    int_0^H F_Phi,A(t,h)dh<=C A^(-1/(1+sigma)),
    F_Phi,A(t,H)<=C_H A^(-p/sigma),                 (BHR3)

where sigma/(1+sigma)<p<min(1,sigma), exactly as in LCA.
The constants may depend on Phi,m and the fixed physical/copy ranges.
No regularity of the actual row or density of the original spatial
law is inserted.

## BHR3. Copy heat and physical time have different limits

For fixed physical t, increasing h adds independent stable spatial
noise. Conditional Jensen gives that E_Phi,A(t,h) is nonincreasing
in h. Hence -partial_h E_Phi,A is a nonnegative measure on positive
copy horizons. The physical-time derivative is used distributionally,
with all its signed time faces.

For w=exp[-a(t+h)] and rectangle [0,T] times [h0,H], define

    P_Phi,A=int w partial_t E_Phi,A,
    H_Phi,A=int w(-partial_h E_Phi,A),
    W_Phi,A=P_Phi,A+H_Phi,A.                       (BHR4)

The definitions are their complete integration-by-parts faces, exactly
as in LCA8--11. They include the weight derivative in each part.
Their sum is the four-face functional because (partial_t-partial_h)w=0.
Subtracting the constant Phi(m) changes neither complete functional.
BHR3 gives

    |P_Phi,A|<=C A^(-1/(1+sigma))                 (BHR5)

uniformly in h0>0. H_Phi,A is nonnegative.

For a fixed law and t, the copied posterior converges in mean square,
on the natural joint coupling, to b_exact=E[I|X_t] as h->0. Indeed
the copy is conditionally independent of I given X, and

 E|b_exact(X_t)-b_(A,t,h)(X_t+G)|^2
       =E b_exact^2-E b_(A,t,h)^2 ->0

by LCA's approximate-observation proof. Uniform continuity of Phi
then gives E_Phi,A(t,h)->E Phi(b_exact). Dominated convergence at
the actual faces and BHR3 prove

 lim_(A->infinity) lim_(h0->0) W_Phi,A(h0,H)
   =int_0^T e^(-at)[E Phi(E[I|X_t])-Phi(m)]dt.       (BHR6)

The entire limit is carried by H_Phi,A, by BHR5. If the original label
is spatially readable, I=chi(t,X_t) at dt dP-almost every point, then

    limit =J_Phi(m)(1-exp(-aT))/a.                 (BHR7)

This is strictly positive for every nonaffine convex entropy.
For the Shannon choice it is the binary entropy
[-m log m-(1-m)log(1-m)] times the same physical-time factor.

For a Phi with bounded derivatives on [0,1], the corresponding
perspective chain rule also has the usual actual spatial-flux meaning
under LVM's signed-cutoff convention. For singular endpoint derivatives
such as Shannon's, BHR4--7 are asserted as exact information/face and
copy-heat functionals. No unproved original spatial-flux integrability
for that singular entropy is needed or claimed.

## BHR4. The actual sharp-family order is also retained

Let the original sharp family supply LCA15's lower-face risk

    Rcal_(A,alpha)(h_alpha)
       =int_0^T E[b_(A,t,h_alpha)(1-b_(A,t,h_alpha))]dt ->0

at each fixed A, with h_alpha->0. Set
D_Phi(s)=(1-s)Phi(0)+s Phi(1)-Phi(s). It is bounded, continuous,
nonnegative, and vanishes at 0 and 1. For 0<r<1/4,

 int_0^T E D_Phi(b)dt
   <=T sup_(s<=r or s>=1-r)D_Phi(s)
                     +2||D_Phi||_infinity Rcal/r.  (BHR8)

Take the actual sharp limit first, then r->0. Thus the lower face
converges to the endpoint chord for EVERY Phi in BHR1. Combining
this with the uniform BHR3 gives the same positive limit BHR7 in
the order alpha->0 first and A->infinity second. No uniform-in-A
sharp trace constant has been assumed.

## BHR5. Exact scope of an entropy cancellation

Take finitely many fixed entropies Phi_j in BHR1 and fixed real
coefficients c_j. Their four-face and physical/copy functionals are
linear in the entropy. In the readable-label or sharp-family order,

    limit sum_j c_j W_(Phi_j,A)
       =[(1-exp(-aT))/a] sum_j c_j J_(Phi_j)(m).      (BHR9)

The physical-time terms all vanish. Therefore a fixed signed linear
combination which cancels this order-one copy heat also cancels the
same order-one fine-face lower quantity. Choosing one nonaffine
convex entropy never cancels it. An affine entropy has both quantities
identically zero.

The same localization can be expressed with any fixed smooth test
w(t,h), supported in 0<t<T and allowed to reach h=0. BHR3 implies
the physical-time distribution tends to zero. Integration by parts
in h shows the copy-heat measures converge against such tests to

    [E Phi(E[I|X_t])-Phi(m)]dt tensor delta_(h=0).    (BHR10)

Thus choosing a fixed weight with w(t,0)=0 removes this boundary heat
and simultaneously removes its lower-face quantity. A-dependent
weights, changing labels, nonconservative source populations, or
entropies with unbounded coefficients could have additional terms;
they are outside BHR9--10 and require their actual derivative/source
budgets. No universal impossibility result for those constructions
is asserted.

## Remaining conclusion

ACT/HRA can transfer whole own-information currents increasingly well,
but changing a static binary entropy cannot turn their shared copy
heat into a vanishing upper bound while keeping the same nontrivial
EWR boundary lower quantity. The useful next operation would have
to supply a genuinely new signed source/transport term, with an
independent payment, rather than rename that common heat.

Exact source reconstructed in full:
LCA, `root_large_copy_current_asymptotic.md`,
`a65d9e5a73d3e7e3f0c0fa7614578907adf795ec`.
Its original-law flattening and all-face conventions are retained.
ACT, `alternative_all_copy_amplitude_current_transfer.md`,
`dc70630b071c3c154155394825f2eadabf8fd336`, and HRA,
`alternative_high_rate_age_uniform_current_transfer.md`,
`e183bdffc9cdea34aa5491c506beae887e3c408e`, motivate the exact scope
test but are not premises for BHR1--10.
