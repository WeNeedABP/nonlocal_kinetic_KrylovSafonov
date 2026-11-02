# Polynomial moments of the actual weighted crossing pressure

Date: 2026-11-02. Author: `/root`.
Status: auxiliary theorem, self-checked; independent reconstruction
requested. The bounded-jump and moment assumptions below are explicit.
This does not identify the ordinary graph velocity on a pressure trace.

## PWM1. Scope and statement

Use two independent copies of an actual scalar kinetic law on a buffered
finite interval I=[s,T]. Let X'=V with continuous X and cadlag pure-jump
martingale V. The increment compensator is even, supported on |w|<=J_0,
has a deterministic upper stable bound, and retains a stable lower floor
on sufficiently small marks. Assume E|X_s|<infinity and, for one integer
k>=0 and one p>1,

    E sup_I |V_t|^[p(2k+1)] < infinity.                 (PWM1)

For the bounded-jump law with uniformly bounded bracket density, finite
initial moment of that order implies PWM1 by the usual stopped Ito/BDG
estimate. One may instead take PWM1 directly as the moment hypothesis.
The buffered nonatomic spatial-law input is the same as WCP.

Put D=X-X', W=V-V', and

    F_k(v,v')=(1+v^2+v'^2)^k.

For a centered Gaussian density g_e and its CDF G_e, define

    A_(e,k)=integral_I g_e(D_t)W_t^2 F_k(V_t,V'_t)dt.

There is a constant depending on the displayed moments, k,p,J_0 and
the upper-row parameters, but not e in (0,1], such that

    sup_e E[A_(e,k)^p] < infinity.                   (PWM2)

Moreover, for every continuous compactly supported interior-time
test phi(t,x),

 E integral_I phi(t,X_t)g_e(D_t)W_t^2 F_k(V_t,V'_t)dt
   -> E sum_(tau in I: D_tau=0,W_tau!=0)
         phi(tau,X_tau)|W_tau| F_k(V_tau,V'_tau).    (PWM3)

The sum has finite absolute expectation for bounded phi. It need not
have finitely many unweighted terms. Thus arbitrary-row weighted
pressure carries all polynomial velocity-label moments paid by PWM1.

## PWM2. The positive tube is an exact polynomial product formula

Let Y_t=P_k(V_t,V'_t), with

    P_k(v,v')=(v-v')F_k(v,v').

Independence and diffuse-time compensators exclude simultaneous jumps
of the two copies. Joint Ito compensation gives

    Y_t=Y_s+M_t-M_s+integral_s^t b_r dr,

where M is a true martingale after the stated moment localization.
For k=0, b=0. For k>=1, the centered second-difference formula and
the bounded mark radius give

    |b_t|<=C_k(1+|V_(t-)|+|V'_(t-)|)^(2k-1).       (PWM4)

Indeed P_k has degree 2k+1; its second derivatives are bounded by
C_k(1+|v|+|v'|+J_0)^(2k-1), and the upper row has finite bounded
second-mark moment. All first-order terms are removed by the stated
martingale truncation, or cancel by even pairing. No derivative of a
state-dependent row is used.

The polynomial growth and PWM1 bound both E sup|Y|^p and the Lp norm
of integral|b|. Therefore M is H^p, with a bound independent of e.
Since G_e(D) is bounded predictable continuous finite variation,

 A_(e,k)=Y_T G_e(D_T)-Y_s G_e(D_s)
              -integral_I G_e(D_t)dM_t
              -integral_I G_e(D_t)b_t dt.            (PWM5)

The last integrand is bounded by |b|, and the bounded martingale
transform is H^p by BDG. The endpoint terms are controlled by Y.
This proves PWM2. The left side is nonnegative, so PWM2 is genuine
uniform integrability, not a cancellation of two uncontrolled terms.

## PWM3. Remove velocity tails before removing tangency

For B>0 let E_B={sup_I(|V|+|V'|)<=B}. Holder and PWM2 give

    sup_e E[A_(e,k) 1_(E_B^c)]
       <=C P(E_B^c)^(1-1/p) ->0.                    (PWM6)

This is a bound on a future path event under the ORIGINAL law; it
does not declare the law conditioned on E_B to be a martingale.

On E_B, F_k is bounded by (1+B^2)^k. WCP's universal subquadratic
tube estimate with p_0<2 therefore gives

 E integral_I 1_(E_B) g_e(D)W^2 F_k 1_(|W|<=a)dt
        <=C_B a^(2-p_0),                            (PWM7)

uniformly in e. For fixed B,a, the transverse meetings in the support
of an interior-time test are finite. Neither velocity jumps at a
meeting, by WCP's actual annular compensation argument. Hence F_k,
W and phi are continuous there, and the deterministic time-to-D
change of variable gives exactly the right-hand crossing weight in
PWM3 with the speed and velocity cutoffs.

PWM2 permits the fixed-cutoff limit in expectation. First remove the
speed cutoff using PWM7. Then remove E_B using PWM6 and monotone
exhaustion/Fatou for the nonnegative crossing sums. This proves PWM3.
For signed phi apply the argument to its positive and negative parts
or use the uniform bound by ||phi||_infinity A_(e,k).

The order is material: low-speed tangency is removed at fixed global
velocity bound; that bound is then removed by the original-law tube
uniform integrability. A global polynomially weighted BPT estimate
is not assumed.

## PWM4. Pressure labels and polynomial entropy currents

At each actual transverse meeting, retain both velocities a=V_tau,
b=V'_tau. Push the positive measure

    (1/2) E sum_tau |a-b|
                  delta_(tau,R_tau,a,b)

to the time--rank base. Its base projection is the actual Pi of WCP.
PWM3 proves local finiteness after multiplication by
(1+a^2+b^2)^k. For a C1 entropy eta with

    |eta'(v)|<=C_eta(1+|v|^(2k)),

the secant satisfies

    |[eta(a)-eta(b)]/(a-b)|
         <=C_(eta,k)(1+a^2+b^2)^k.                  (PWM8)

Consequently the signed crossing current with weight

    (1/2) sign(a-b)[eta(a)-eta(b)]

is a well-defined locally finite Radon measure. Its total variation
is bounded by the corresponding positive polynomial pressure moment.
For eta(v)=v the current is Pi; for eta(v)=v^2/2 its density relative
to the velocity-labeled pressure is (a+b)/2. These are actual crossing
secants. They are not eta'(u(t,m)) evaluated at a singular receiving
rank.

When the actual generator L eta is integrable, the usual cumulative
entropy balance can also be obtained through actual independent spatial
observation, as in CPP/HBC. The polynomial bound above supplies the
uniform integrability of the observed two-copy covariance flux, so the
same crossing limit identifies that aggregate current. This extension
does not require a finite unweighted crossing count or a BV pathwise
rank. The statement retains the separate source integrability premise.

## PWM5. Exact limitation

The moment bound concerns the two ACTUAL crossing velocities. It does
not pay a product of Pi with an arbitrary representative of the ordinary
graph field u, nor pi_e u_e/D_e for direct H regularization. Identifying
those traces is still a research obligation. The theorem has no claim
about untruncated stable tails lacking the required polynomial moments,
and does not by itself exclude a whole graph or prove the target.

Sources: WCP `rank_universal_weighted_crossing_pressure.md`, blob
`5bcb52cbbf46275b1e57798ebeffcb5b6f1038ca`; CPP
`rank_canonical_pressure_product.md`, blob
`9a7dcc53d745e234faa5c76c93d28e9276808273`; the universal BPT profile
is checked in the root WCP/BHS audit. All three source statements were
read in full before this extension.
