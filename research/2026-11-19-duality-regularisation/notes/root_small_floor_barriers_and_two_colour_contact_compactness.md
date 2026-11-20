# Small-floor anchor barriers and uniform future two-colour contact compactness

Date: 2026-11-19. Author: `/root`.

Status: new auxiliary barrier construction and native contact theorem;
independent audit requested. This repairs the explicit fixed negative
barrier floor in the previous future-time small-height argument. It does
not supply a relative rare-cohort source bound or a target proof.

## 1. Inputs, and the order that avoids a circular constant choice

Write `sigma=2s`, `q=1+sigma`, and

    d0((x,v),(x',v'))=(|v-v'|^8+|x-x'|^(8/q))^(1/8).

Use the original-provenance sharp native profile U and its two anchors
`U(0,z_i)=i`, `d0(z_0,z_1)=1`, from ZBU32, Git blob
`13364903477669cc33c67f721b252a011b191c57`. Retain its complete original
classical approximation and all future-time and full-receiver hypotheses.
In particular U has the global unit same-time d0^alpha modulus.

The quantitative cone theorem in
`mollification_quantitative_velocity_cone_gap.md`, blob
`4a6711adc189d4be761ff27f1fc9906d98a22a21`, supplies already fixed
structural `beta>0`, `tau>0`, `alpha_cone>0` such that

    |U(t,z)-U(t,z')| <= (1-beta alpha)d0(z,z')^alpha     (B1)

when `alpha<alpha_cone` and
`|x-x'|<=tau d0(z,z')^q`. Its proof and independent audit
`b086cdd1f707c991b7d5205d074340bf8fbc441d` use the OLD fixed barriers.
Thus beta is a property of U in the declared native class. It is fixed
BEFORE the new barrier below is chosen. We do not re-run that proof with
the new source constant and call its possibly smaller output beta.

## 2. A smooth exact-anchor barrier with an arbitrarily small floor loss

Choose `0<delta<1/8`. Let chi_delta be a smooth radial cutoff with

    0<=chi_delta<=1,
    chi_delta(r)=0 for r<=1-2delta,
    chi_delta(r)=1 for r>=1-delta,
    |chi_delta'|<=C/delta, |chi_delta''|<=C/delta^2.

Define, with the zero value used on the initial constant interval,

    ell_delta(r)=chi_delta(r) log r,
    B_(alpha,delta)(z)=exp(alpha ell_delta(d0(z,0))).    (B2)

Then

    ell_delta(r)>=log r for r>0,
    ell_delta(1)=0,
    ell_delta(r)=log r for r>=1-delta,
    min ell_delta>=log(1-2delta)=:-c_delta,
    c_delta<=4delta.                                   (B3)

The first inequality uses that log r is negative on the transition
interval. Thus the barrier majorizes d0^alpha, has the exact value one
at EVERY unit anchor displacement, and is bounded below by
`exp(-c_delta alpha)`. It is constant near the origin and has the
required C1 position and C2 velocity regularity. The eighth-power gauge
is sufficiently smooth away from its zero; its possible nonsmoothness
at zero is inside the constant region.

The following bounds hold for `0<alpha<=alpha0`, with a fixed
`alpha0<min(1,sigma)/4`:

    ||D_(x,v) B_(alpha,delta)||_infinity <= C alpha,
    ||D_(x,v)^2 B_(alpha,delta)||_infinity <= C alpha/delta,
    |v.grad_x B_(alpha,delta)(x,v)| <= C alpha.        (B4)

The first and third constants are uniform in delta. In the transition,
`|log r|<=C delta`, so differentiating chi_delta log r costs at most
a constant once, and at most C/delta twice. Outside it the standard
radial derivative bounds apply. In particular, at large gauge radius r,
`|grad_x B|<=C alpha r^(alpha-q)` and `|v|<=r`, giving the last bound.

Let `J_a w=(a w,w)`, where |a| is bounded by a fixed constant. With
`nu(dw)=|w|^(-d-sigma)dw`, the full absolute paired integral satisfies

    sup_z int |delta_(J_a w)^2 B_(alpha,delta)(z)|nu(dw)
                  <= C alpha A_sigma(delta),           (B5)

where one may take

    A_sigma(delta)=1+delta^(1-sigma)+int_delta^1 r^(-sigma)dr.

Indeed, for |w|<=delta use the second derivative bound from (B4);
for delta<|w|<=1 use its uniform first derivative bound. For |w|>1,
the gauge triangle inequality gives a radius change at most C|w|.
The radial first derivative bound then gives

    |B(z+J_a w)-B(z)| <= C alpha |w|^p,

for a fixed `alpha0<p<sigma`, after enlarging the constant. Integrating
this tail proves (B5). No receiver has been omitted.

Thus A_sigma is uniformly bounded as delta decreases if sigma<1;
it grows at most logarithmically at sigma=1 and as delta^(1-sigma)
if sigma>1. In ALL orders each fixed delta gives a finite structural
constant. Only this last fact is needed for the contact theorem.

## 3. Native fields and their genuine source constants

Put `zbar_i(t)=(x_i+t v_i,v_i)`, and abbreviate
`B_i(t,z)=B_(alpha,delta)(z-zbar_i(t))`.
The exact-anchor comparison from MAP29 can be reconstructed with this
barrier without changing the original law. From the original process
started at z_i and the unit same-time modulus,

    U(t,z)-i <= E B_(alpha,delta)(z-Z_t),
    i-U(t,z) <= E B_(alpha,delta)(z-Z_t).

To bound the expectation, use at intermediate time r the future-predicted
test `B_(alpha,delta)(z-(X_r+(t-r)V_r,V_r))`.
Its free transport derivative is exactly zero. A jump w changes its
arguments by `-J_(t-r) w`, so (B5), the original upper row bound and
the full paired generator give

    E B_(alpha,delta)(z-Z_t)
                <=B_(alpha,delta)(z-zbar_i(t))+C_delta alpha t. (B6)

All optional-stopping and true-tail passages use the same subcritical
growth and original-law moment bounds as MAP29. They are uniform in
alpha in the declared ceiling; delta is fixed here. In particular

    U(t,z)<=B_0(t,z)+C_delta alpha t,
    1-U(t,z)<=B_1(t,z)+C_delta alpha t.               (B7)

Choose a fixed `C_*>=C_delta` and define

    h0=(U-1+B_1+C_* alpha t)/alpha,
    h1=(B_0-U+C_* alpha t)/alpha.                     (B8)

These are globally nonnegative on the working strip, and their own
anchor births are exactly zero. The centered material derivative in
(B4), (B5), and the original homogeneous equation give the source bound

    (T+L_original)h_i <= C0_delta.                    (B9)

The constant C0_delta is finite and structural after delta is chosen;
it is not asserted independent of delta for sigma>=1. The original
classical-stage fields use precisely ZBU's cutoff correction E_j, with
B_i replaced by this barrier. Their complete receivers and the source
error `(residual_j+C M_j R_j^(-sigma))/alpha` remain unchanged in form.
The new fields should not be identified with the old frozen ZBU fields.

## 4. First geometric fact: one of two low contacts is uniformly bounded

At a common time t, suppose

    h0(t,z^0)<=H,     h1(t,z^1)<=H.                    (B10)

Let

    R0=d0(z^0,zbar_1(t)),
    R1=d0(z^1,zbar_0(t)),
    D=d0(z^0,z^1).

The unit modulus and (B8), with the favorable `2C_* alpha t` dropped,
give

    B_1(t,z^0)+B_0(t,z^1)-1 <=D^alpha+2alpha H.       (B11)

The two ballistic anchors stay in a fixed compact for bounded t, so
their distance is bounded by a fixed A>=1. Write `M=max(R0,R1)` and
`m=min(R0,R1)`. If m<A it is already bounded. Otherwise m>=A>=1,
both barriers equal their exact radius powers, and D<=M+m+A. Concavity
of the power yields

    (M+m+A)^alpha-M^alpha
       <=alpha(m+A)M^(alpha-1)<=2alpha m^alpha.

Consequently, for alpha<=1/4,

    (1-2alpha)m^alpha<=1+2alpha H,
    log m<=2H+4.                                     (B12)

Thus at least one original contact lies in a compact depending only
on H, the anchor compact and the fixed time strip, UNIFORMLY as alpha
decreases. No cone hypothesis or source estimate was needed for this
first fact. This is stronger than choosing an opposite low contact
whose boundedness has not been justified.

## 5. Both contacts on bounded forecast strips are uniformly bounded

Fix `A_f,C_f<infinity`, a common forecast coefficient c with
`|c|<=C_f`, and suppose the two contacts in (B10) have the form

    z^i=(a_i-c v_i,v_i),        |a_i|<=A_f.             (B13)

There are structural choices delta,H>0 and a finite R such that
EVERY such pair satisfies `|v_0|+|v_1|+|x_0|+|x_1|<=R`, uniformly
for all sufficiently small alpha and all times in the fixed strip.

Choose these constants in the following order:

    beta,tau,alpha_cone from the OLD cone theorem;
    delta so c_delta<=beta/16;
    0<H<=beta/16;
    alpha<=min(alpha_cone,alpha0,1/4).

By (B12), one contact z^s is uniformly bounded. If the other contact
z^l escapes, (B13) gives `|x^l-x^s|<=C(1+|v_l|)`, whereas
`D>=|v_l-v_s|` grows linearly in |v_l|. Since q>1, the pair eventually
satisfies the cone condition in (B1), uniformly in alpha and time.

Let `R_l` denote the large contact's distance to its own opposite
ballistic anchor. The bounded contact and anchors give `|D-R_l|<=C`.
For large R_l, its barrier is exactly R_l^alpha, and the other barrier
is at least `exp(-c_delta alpha)>=1-c_delta alpha`. Replacing the
unit modulus in (B11) by (B1) therefore gives

    beta D^alpha
      <=2H+c_delta+(D^alpha-R_l^alpha)/alpha
      <=2H+c_delta+C R_l^(alpha0-1).                 (B14)

The last term tends to zero uniformly in alpha. The first two sum
to at most `3beta/16`. For all sufficiently large R_l the right side
is below beta/2, while D>=1 implies the left side is at least beta.
This contradiction bounds the second contact uniformly as claimed.

The radius may depend on the fixed forecast bounds and on beta; it is
not required to be small. Its independence of alpha is the new point.
The construction is valid for EVERY `0<sigma<2`. Large C0_delta only
changes the permissible source horizon; it does not change the already
fixed beta used in (B14).

## 6. Witness formulation and the classical approximation

The theorem has a useful deterministic formulation. At a fixed time,
if each colour has at least one low original point of height at most H
in a prescribed bounded forecast strip, then ALL points of either
colour with that height in the strip belong to the same uniform compact.
To bound any candidate, pair it with an existing opposite-colour witness
and apply Sections 4--5. The witnesses themselves need not have been
chosen inside a previously known velocity compact.

A separate source-law construction can certify existence of witnesses,
for example by showing positive mass of bounded forecast centres with
own height below a strictly smaller threshold. That existence assertion
must be proved on its actual law; it is not furnished by this geometric
theorem or inferred inside a rare successful cohort.

For the inherited classical approximation, use strict heights below H
and first fix alpha. On the approximation box the corrected h_(i,j)
are bounded below by the corresponding native h_i up to
`delta_j/alpha`, and this error tends to zero. Outside twice the growing
box the explicit `2M_j` correction gives height of order 1/alpha,
so no low candidate is introduced there. Any two strict low contacts
therefore obey the native argument with slightly enlarged H once j is
large. This preserves the required fixed-alpha classical limit and the
full receiving fields. It does not assert source validity for a lone
colour with no opposite witness.

## 7. Remaining interface

This note removes the particular future-time barrier-floor obstruction
to small-height two-colour compactness, including the previously unpaid
boundedness of one witness. It does not make an unconditional O(T) height
bound smaller than a rare overlap mass, and it does not change the law
under which the original receiving reserve was paid. A focal selected
law, a forecast-only overlap theorem, and a same-history source estimate
still have to be matched before drawing any target conclusion.
