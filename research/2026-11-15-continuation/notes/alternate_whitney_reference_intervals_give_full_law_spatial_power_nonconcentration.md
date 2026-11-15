# Whitney reference intervals give full-law spatial power nonconcentration

Date: 2026-11-15 UTC.
Authors: `/root` and `/root/independent_route`.
Abbreviation: **WPI**, version 1.
Status: complete candidate theorem; fresh independent audit requested.

Provenance: `/root` proposed the adaptive Whitney interval reference,
its negative-width potential, and the final power upgrade. The authors
jointly reconstructed the exact conditional reference law, likelihood
moment, long-interval extraction, and amplitude summation.
`/root/independent_route` supplied HTI's full holding/mark product
domination. Earlier DWG, FIO and QFO inputs retain their stated authors.
This joint reconstruction is not an independent audit.

## 1. Exact actual-law theorem and its scope

Work on R_x^d times unwrapped R_v^d with the literal global transport
X'=V and the normalized complete stable symbol |eta|^sigma,
0<sigma<2. The ONE row is

    q_epsilon(t,x,v,w)=a_0+epsilon sum_j 1_(B_j)(w)
       cos[xi_j.x+(zeta_j-t xi_j).v+theta_j],
    a_0>0, |epsilon|<a_0.                        (WPI1)

The finite even physical mark sets B_j are pairwise disjoint and their
union has finite intensity. All other marks retain the full baseline.
The vectors xi_j,zeta_j and phases theta_j are arbitrary. In particular
there is no phase/mark matching, bounded frequency, or sparsity premise.
The same theorem holds on a spatial torus when the xi_j are integer.

For an initial finite signed phase measure of total variation at most
M, let Phi_epsilon(t;k) be the spatial Fourier transform of its actual
forward law. Fix h>0. There exist C<infinity and gamma>0, depending
only on d,sigma,a_0,h and |epsilon|/a_0, such that

    integral_h^(2h) |Phi_epsilon(t;k)| dt
                         <= C M (1+|k|)^(-gamma),
    integral_h^(2h) |Phi_epsilon(t;k)|^2 dt
                         <= C M^2 (1+|k|)^(-gamma).            (WPI2)

The constants are uniform over the finite mark family, its intensity,
all phase frequencies, and the initial velocity distribution. One may
take 0<gamma<1/4. If the initial measure is positive and nu_t is its
spatial marginal, then

    integral_h^(2h) sup_x nu_t(B_r(x))^2 dt
                                      <= C M^2 r^gamma        (WPI3)

for all sufficiently small r, uniformly over the same class.

These are actual-law POWER bounds. They improve QFO/QFR's subpower
single-frequency and small-ball conclusions. WPI2 is still a
SINGLE-frequency estimate; WPI3 is still a small-ball estimate. No
spatial L2 density, arbitrary-small-volume-set estimate, colored-law
overlap, bounded-data Holder smoothing, or unrestricted target theorem
is asserted. In particular WPI does not contradict LGC.

## 2. Exact positive word weights and a reserve in the damping

The full finite-interlacing law and the Duhamel formula are the ones
in DWG/QFR. Write R_K for the coefficient of epsilon^K, not the Kth
derivative. Its absolute value is bounded by M W_K, where W_K is the
sum of the positive order-K word weights

    2^(-K) product_l A_(j_l)(eta_(l-1)(a_l))
       exp(-a_0 J) da_1 ... da_K,
    0<a_1<...<a_K<t,

    A_j(eta)=integral_(B_j)[1-cos(eta.w)]nu_sigma(dw),
    J=sum_(l=0)^K integral_(a_l)^(a_(l+1)) |eta_l(u)|^sigma du,
    a_0(age)=0, a_(K+1)=t,
    eta_l(u)=u(k+S_l)+Z_l-tS_l.                 (WPI4)

Here S_l=sum_(i<=l)e_i xi_(j_i) and
Z_l=sum_(i<=l)e_i zeta_(j_i). Constant phases have modulus one and
do not change these positive weights. The row bound is W_K<=a_0^(-K).

Fix a number c with |epsilon|<c<a_0, and put d_0=a_0-c>0. The case
epsilon=0 is free and can be treated directly. The damping factor is
split as exp(-a_0 J)=exp(-cJ)exp(-d_0J). The first factor generates an
exact probability holding clock; the second pays frequency localization.
No physical mark or term of the original row is deleted.

For current prefix S,Z and incoming age a, put H=k+S and

    y(t)=aH+Z-tS,   R(t)=|y(t)|+|H|^[1/(1+sigma)].

The next positive clock, including the physical mark, has kernel

    K_t(ds,dw)=c[1-cos((y(t)+sH).w)]
        exp[-c integral_0^s|y(t)+uH|^sigma du]ds nu_sigma(dw).   (WPI5)

Give its physical mark an independent sign e in {+1,-1}. If w is in
B_j, update the prefix by (e xi_j,e zeta_j), and the absolute age by
a+s. If w is outside the union of the B_j, kill the word. Retain it
only when a+s<t. For k!=0 any identically-zero clock is excluded by
the relation H=k+S; a possible single exceptional t is null.

After j retained transitions, these probabilities equal c^j times
the positive arrival weights with damping c. They are expansion-clock
probabilities, not asserted to be the original phase-process jump times.

## 3. A complete product reference for one holding transition

Let Z_sigma=integral min(|w|^2,1)nu_sigma(dw). HTI4 proves that there
are kappa>0 and C_0>=1, depending only on d,sigma,c, such that

    K_t <= C_0 Q_[R(t)],

    Q_R(ds,dw)=(kappa/Z_sigma) exp(-kappa R^sigma s)
                             min(R^2|w|^2,1)ds nu_sigma(dw).  (WPI6)

Each Q_R is a probability: it is the product of an exponential waiting
law of rate kappa R^sigma and the normalized radial physical-mark law
Z_sigma^(-1)R^(-sigma)min(R^2|w|^2,1)nu_sigma(dw).

For completeness, normalize u=R^sigma s, a'=y/R, b'=H/R^(1+sigma).
Then |a'|+|b'|^[1/(1+sigma)]=1 and the affine action is at least k u
for u>=1. The ratio K_t/Q_R is bounded by
C(1+u)^2 exp(kappa u-cJ(u)), which is uniformly bounded if kappa is
small enough. This is a JOINT bound for wait and mark; their actual
conditional independence is not assumed.

The explicit formula also gives

    Q_r >= (r/R)^2 Q_R,                 0<r<=R.  (WPI7)

The slower exponential increases, and the ratio of the two truncated
quadratic physical-mark factors is at least (r/R)^2. This estimate
retains all waiting times and all physical marks.

## 4. A uniform-entropy Whitney partition of an interval

Let I be any interval of length ell>0, and fix the current history.
If S=0, use I as its single child; R is independent of t. Otherwise
write

    t_*=[(aH+Z).S]/|S|^2,
    delta=[|y_perp|+|H|^[1/(1+sigma)]]/|S|,

where y_perp is the component of aH+Z orthogonal to S. Then

    (|S|/sqrt2)(|t-t_*|+delta)
        <= R(t) <= |S|(|t-t_*|+delta).           (WPI8)

Bisect I dyadically until a child J first satisfies

    length(J) <= dist(t_*,J)+delta.              (WPI9)

These maximal good leaves partition I up to a null set. If delta=0,
the only possible point refined forever is t_*. On each leaf,

    sup_J R <= 2sqrt2 inf_J R.

Choose r_J=(inf_J R)/2. Then r_J/R(t) belongs to
[1/(4sqrt2),1/2] for t in J. WPI6--7 consequently give the common
pointwise domination

    K_t <= D Q_(r_J), t in J,   D=32 C_0.       (WPI10)

The leaf fractions p_J=length(J)/ell have a uniform Renyi-width bound:
for 0<beta<=1/2,

    sum_J p_J^(1-beta) <= C_beta,
    C_beta <= exp(C beta),                      (WPI11)

with a numerical C. To see the uniformity, a bad dyadic interval of
length L has dist(t_*,J)<L. At each depth there are at most four such
parents, hence at most eight terminal leaves at the next depth. If a
uniform point in I has leaf depth D_I, then
P(D_I>m)<=16*2^(-m). Since the leaf fractions sum to one,

    sum_J p_J^(1-beta)=E 2^(beta D_I)
      <=1+16(2^beta-1)/(1-2^[-(1-beta)]).

This is at most exp(C beta) on 0<beta<=1/2. The single-child case is
included. The estimate is uniform even when delta tends to zero, the
projection root lies at an endpoint, or the original interval is tiny.

## 5. The exact reference law preserves a uniform interval posterior

Fix the observed frequency k, and start external time t uniformly on
I_0=[h,2h]. The reference history records every chosen Whitney leaf,
waiting age, complete physical mark, and independent sign.

Inductively, under the reference law Q and conditional on an alive
recorded history, t is uniform on a recorded interval I. Partition I
as in Section 4. The leaf containing t is recorded. Conditional on
that leaf J, sample the next wait/mark from Q_(r_J), independently of
t; sample the sign independently. Apply exactly the same mark-union
and true-horizon retention rules as in WPI5.

For a sampled new absolute age b, an alive next history has

    I_new=J intersect (b,infinity).              (WPI12)

Its conditional external-time distribution is uniform on this interval.
This follows directly: the reference wait/mark density is constant as
a function of t in J, and retention adds only the indicator t>b.
The physical mark label and its sign add no t-dependent weight within
J. This is a property of the constructed REFERENCE law; no uniformity
of the true posterior is asserted.

Let ell_j be the length of the alive recorded interval after j steps.
Set any alive-weighted expression to zero on dead histories. For a
fixed next output let p=length(I_new)/length(J). Its contribution to
the conditional negative-width expectation is

    [length(J)/ell] p [p length(J)]^(-beta)
       =ell^(-1)length(J)^(1-beta)p^(1-beta)
       <=ell^(-1)length(J)^(1-beta).

Integrate the probability reference and sum the leaves. WPI11 gives

    E_Q[1_alive ell_j^(-beta)]
                              <= C_beta^j h^(-beta).           (WPI13)

In particular there is no inverse survival-probability loss at the
finite horizon. We retain a subprobability and its new interval width;
we do not normalize the retained transition and discard its mass.

## 6. True/reference likelihood moments

Augment the true positive clock with the SAME deterministic Whitney
labels and interval update rule. These labels depend only on t and
the recorded history. On an alive history, the true/reference
likelihood for the next wait/mark is K_t/Q_(r_J), bounded by D.
The signs, cell indicators and retention indicators agree under the
two laws. Let L_j=dP_j/dQ_j be the joint likelihood on external time
and alive j-step histories.

For every p>1,

    E_Q L_j^p <= D^[(p-1)j].                    (WPI14)

Indeed, conditional on the FULL previous information, including t,
the next likelihood l satisfies l<=D and
E_Q[l 1_retained]<=1. Thus E_Q[l^p 1_retained]<=D^(p-1).
Iterating proves WPI14. This argument remains valid when the true
external-time posterior is highly nonuniform. It does not multiply
unconditional one-step information bounds under changing priors.

## 7. Extract a long free interval before summing the suffix

For an order-K word, partition its age simplex by the first free
interval of length at least t/(K+1), and call its index j in {0,...,K}.
The interval has length at least h/(K+1). For j>=1, affine norm
equivalence, uniformly over its location in [0,2h], gives

    J >= b_K[|k+S_j|^sigma+|Z_j-tS_j|^sigma],
    b_K >= b_(sigma,h)(K+1)^[-(1+sigma)].        (WPI15)

Use the unused exp(-d_0J) factor to extract this age-independent
localization, THEN drop the simplex-piece restriction. Sum every older
suffix with the exact c-clock row bound c^[-(K-j)]. The remaining
prefix equals c^(-j) times its true retained clock probability. Hence

    W_K^j(t,k) <= c^(-K) E_(P^(k,t))
       [1_alive after j steps F_(K,j)(t)],

    F_(K,j)(t)=exp{-d_0 b_K[|k+S_j|^sigma
                                      +|Z_j-tS_j|^sigma]}.   (WPI16)

There is no word weight left outside this exact probability interface.
The j=0 case instead retains the baseline localization
exp[-c_h d_0 |k|^sigma (K+1)^[-(1+sigma)]].

Fix 0<beta<=1/2 and a conjugate pair p,p'>1. Put N=|k|>=1.
Conditional on any alive reference history, t is uniform on I_j.
If |S_j|>=N/2, projection on S_j gives

    E_Q[F_(K,j)^p' | history]
       <=min{1, C(K+1)^[(1+sigma)/sigma]/(N ell_j)}
       <=C(K+1)^[beta(1+sigma)/sigma]
                                             N^(-beta)ell_j^(-beta).

If |S_j|<N/2, then |k+S_j|>=N/2. Its exponential gives the same
bound, since ell_j<=h and exp(-u)<=C_beta u^(-beta/sigma).
All constants are structural; p'>1 only improves the exponential.
Integrating WPI13 therefore yields

    E_Q[1_alive F_(K,j)^p']
       <=C(K+1)^[beta(1+sigma)/sigma]
                                  N^(-beta) C_beta^j h^(-beta).

Holder's inequality with WPI14 gives, writing gamma=beta/p',

    E_P[1_alive F_(K,j)]
       <=C(K+1)^[gamma(1+sigma)/sigma] N^(-gamma)
                                           (D C_beta)^(j/p'). (WPI17)

The j=0 baseline term satisfies the same bound with j=0. Summing
j=0,...,K and restoring the length h of the initial time prior gives

    integral_h^(2h) W_K(t,k)dt
       <=C c^(-K)(K+1)^[1+gamma(1+sigma)/sigma]
                    (D C_beta)^(K/p') N^(-gamma).             (WPI18)

This is the crucial common-output estimate at ONE observed frequency.
The reference history may depend on k. No sum over k has been inserted
into WPI13 or WPI14.

## 8. Sum every interaction order at any fixed contrast reserve

Take, for example, beta=1/4. Since |epsilon|/c<1, choose p'>1
sufficiently large that

    (|epsilon|/c)(D C_beta)^(1/p')<1.            (WPI19)

Then gamma=beta/p'>0 is structural. Multiplying WPI18 by |epsilon|^K
and summing all K is legitimate and converges geometrically with a
polynomial order factor. The free K=0 term has stronger exponential
decay. Thus

    integral_h^(2h)|Phi_epsilon(t;k)|dt
        <=M sum_(K>=0)|epsilon|^K integral_h^(2h)W_K(t,k)dt
        <=C M N^(-gamma).

The expansion is the actual finite-row Duhamel expansion, and its
pointwise absolute convergence also follows from the independent exact
bound W_K<=a_0^(-K). Because the original row is positive and its full
law is conservative, |Phi_epsilon(t;k)|<=M. This proves the second
estimate in WPI2 immediately. Bounded frequencies are absorbed by the
same contraction bound.

## 9. Small balls and kinetic rescaling

For positive nu_t, the complete sinc-kernel argument in QFR gives

    sup_x nu_t(B_(c/N)(x))^2
       <=C N^(-d) integral_(|k_i|<=CN)|Phi_epsilon(t;k)|^2 dk.

Since gamma<1/4<d, the integral of (1+|k|)^(-gamma) over that box is
at most C N^(d-gamma). Integrating in time proves WPI3 directly with
the SAME gamma. On the torus, use the identical Fejer argument and
the corresponding lattice sum. No spatial density is assumed.

The full real-frequency class WPI1, including constant phases, is
closed under the kinetic transformations written in QFR. Consequently
the probability version, restarted at a deterministic phase and time,
has the scale-invariant form

    integral_tau^(2tau) sup_x P(X_t in B_r(x))^2dt
       <=C tau [r/tau^(1+1/sigma)]^gamma         (WPI20)

for r sufficiently small relative to tau^(1+1/sigma), after shifting
the time origin. Arbitrary finite positive initial mixtures have the
same bound with their mass squared. There is no initial velocity
moment premise.

## 10. Remaining mathematical obligation

The dense finite multifocal class now has a uniform actual-law power
nonconcentration estimate at every kinetic scale. The reference
construction closes the earlier posterior-prior obstruction for this
single-frequency purpose by recording extra interval labels; it does
not pretend that a true posterior is uniform.

The remaining output gap is precise: the reference interval law depends
on the observed frequency. WPI does not give a common reference budget
over a whole lattice/continuous frequency block, nor control arbitrary
bounded spatial classifiers. Small-ball control alone does not imply
absolute continuity or overlap of colored laws. Extending this
reference method to a common frequency/output norm, or obtaining a
different genuine overlap mechanism, is required before any conclusion
about the exact unrestricted Holder target.

## Exact supporting versions

- HTI v1, `alternate_full_affine_holding_transitions_have_bounded_external_time_information.md`,
  blob `0b8044d177f4f4d61410c673bde3827a345b3464` (only its joint domination is needed).
- DWG v1, `alternate_dense_interaction_words_retain_time_integrated_frequency_localization.md`,
  blob `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`.
- FIO v1, `lag_all_finite_interaction_coefficients_have_uniform_spatial_occupation_bounds.md`,
  blob `6331c39242d9ddd3b143cc7366762bc13d6bc410` (the suffix/localization order).
- QFR v1, `lag_real_space_nonconcentration_and_kinetic_rescaling_closure.md`
  blob `ab4f2535159c194c7d61fa66488c0eb59b669efc`
  (the real-space positive-kernel conversion and exact rescaling algebra).

No extension to all Borel increment-even stable-comparable rows, or to
PCE's different transport outside the target velocity ball, is made.
