# DHC36 — A logarithmic receiving conjugate and its observation-noise cap

21 November 2026. Author: `/root/height_particles`.
**Auxiliary full-row lower estimate and failed closing comparison;
independent audit requested.**

A double-exponential tail height weight has an exact logarithmic
receiving conjugate. Its complete original-row negative cost is
sublinear in log inverse Brier risk. This does not close the native
argument: the hard-cap observation noise limits the rate of its
native fine face. That limitation is explicit in Section 7.

## 1. A weight with an explicit inverse derivative

For epsilon>0 and H>=0 set

    u=1+epsilon H,       Q=exp(u)>=e,
    T(u)=integral_u^infinity exp[-exp(r)]dr
        =integral_Q^infinity exp(-s)ds/s,
    g(H)=T(u)/T(1),
    kappa(Q)=exp(-Q)/T(u),
    b(H)=-g'(H)/g(H)=epsilon kappa(Q).                      (D1)

If E has the exponential law of mean 1, then

    T(u)=exp(-Q) E[(Q+E)^(-1)],
    Q<=kappa(Q)<=Q+1.                                     (D2)

The lower bound uses monotonicity and the upper bound uses
convexity of x^(-1). Both g and sqrt(g) are convex decreasing:

    g g''/(g')^2=Q E[(Q+E)^(-1)]
                  >=Q/(Q+1)>=e/(e+1)>1/2.                 (D3)

In particular -g' is bounded by C epsilon, and the true convexity
debit dominates the actual square-root jump square, as in WTA36.
For a genuine HSP height with source at most A, the convex chain
source is -A b(H)g(H), with favorable actual convexity/singular
remainders. Its bounded-coordinate passage is the same as WTA36:
use H_R=RH/(R+H), retain the admissible-graph singular signs, and
pass nonnegative remainders by Fatou. No finite-stage height
uniform integrability is assumed.

Write ell(H)=-log g(H). The tail upper bound T(u)<=exp(-Q)/Q
gives, for one fixed structural C,

    Q<=C[1+ell(H)],
    b(H)<=C epsilon[1+ell(H)].                            (D4)

The parameter epsilon will remain explicit in the physical
source. All constants in the receiving estimates below are
independent of epsilon.

## 2. Exact all-receiver logarithmic conjugate

Define

    psi(s)=0 for s<=e,    psi(s)=log(s/e) for s>e,
    r(s)=1+psi(s),
    G(s)=E psi(s+E).                                      (D5)

Integration by parts above e and the exponential memoryless
identity below e give globally

    G(s)=r(s)-1+exp(s)T(r(s)).                             (D6)

For each real a minimize over every true receiving height Y>=0:

    f_H(a)=inf_(Y>=0)
       {exp(a)g(Y)/g(H)-1+b(H)(Y-H)}.                      (D7)

Since -g'(Y) is a fixed positive multiple of
exp[-exp(1+epsilon Y)], the unique minimizer is

    1+epsilon Y=r(Q+a).

This includes the boundary Y=0 whenever Q+a<=e. Substituting
D6 proves the exact formula

    f_H(a)=kappa(Q)[G(Q+a)-G(Q)]
          =kappa(Q)E[psi(Q+a+E)-psi(Q+E)].                 (D8)

Thus f_H is increasing, f_H(0)=0, f_H'(0)=1, and

    f_H(a)>=-1-b(H)H.                                    (D9)

The floor in D9 is of order -Q log Q, not merely -Q. It must
not be discarded in a receiving or tail estimate. The function
G is C^1 with locally bounded second derivatives on both sides
of its threshold e; its derivative agrees across that threshold.
The usual paired principal value therefore exists for the smooth
observation ratios used below.

## 3. Full original-row lower bound with a nonaffine log ratio

Fix max(1,sigma)<r<=2. Suppose a(0)=0 and

    a(w)>=zeta.w-c|w|^r,       c>=0.                       (D10)

Let k(w)=k(-w) be any original measurable row with
0<=k(w)<=Lambda. For every finite H,

    PV integral f_H(a(w))k(w)|w|^(-d-sigma)dw
      >=-C { |zeta|^sigma Q^(1-sigma)log Q
             +c^(sigma/r)Q^(1-sigma/r)log Q }.            (D11)

There is no positive affine claim here, and the lower ellipticity
lambda is not used. A positive-infinite left side has its natural
extended lower-bound meaning. For a ratio of bounded smooth
positive convolution tests the complete paired integral is finite.

Here is a direct proof with all threshold effects retained. Fix
y>=e and put

    rho=min{y/(4|zeta|),(y/(4c))^(1/r)},

where a zero denominator contributes +infinity. If |w|<=rho,
both y+/-zeta.w-c|w|^r are positive. Since
psi(v)>=log(v/e) whenever v>0, and psi(y)=log(y/e),

    psi(y+zeta.w-c|w|^r)
      +psi(y-zeta.w-c|w|^r)-2psi(y)
       >=-C {c|w|^r/y+|zeta|^2|w|^2/y^2}.                (D12)

For example write a_0=zeta.w/y and b_0=c|w|^r/y. Their
absolute sizes are at most 1/4, and the logarithmic pair is
log[(1-b_0)^2-a_0^2]>=-C(b_0+a_0^2). This also proves D12
when a receiving argument lies below e, because replacing its
negative logarithm by zero only increases the true psi.

Outside the ball the pair is at least -2log(y/e). Integrating
the near estimate and this far floor against the even original
row gives

    (1/2) integral paired increment k(w)|w|^(-d-sigma)dw
       >=-C log y { |zeta|^sigma y^(-sigma)
                       +c^(sigma/r)y^(-sigma/r) }.       (D13)

Indeed the near terms are at most C rho^(-sigma), because
c rho^r/y and |zeta|rho/y are bounded; the far term is at most
C log y rho^(-sigma). The assumptions r>sigma and sigma<2
pay the two near integrals. If both zeta and c vanish, the
inequality follows directly by monotonicity of f_H.

First apply D13 on truncated annuli, then use D8 with y=Q+E.
For any fixed a_0>0,

    E[(Q+E)^(-a_0)log(Q+E)]
       <=C_(a_0) Q^(-a_0)log Q.                          (D14)

This follows on writing Q+E=Qv and bounding
v^(-a_0)[1+log(v)/log Q] uniformly for v>=1. Multiplication
by kappa(Q)<=Q+1 proves D11. The passage to full marks uses
the integrable negative majorant in D12--D13; any extra positive
threshold contribution passes by Fatou. It does not subtract two
undefined infinite quantities.

## 4. Same actual receivers and exact frozen Brier tests

Let J_h be the same positive kinetic observation kernel for both
colors. For its frozen Brier first variation beta_i(Y) in [0,1]
define

    B_i(z)=integral beta_i(Y)J_h(Y-z)dY.

Assume the original two weighted populations have positive mass;
then B_i>0. If log J_h has a global lower first-order remainder
c_h|Mw|^r, WNC36's conditional Jensen argument gives D10 for
a(w)=log[B_i(z+Mw)/B_i(z)] with the corresponding score zeta.
The true individual receiver satisfies

    g(H')B_i(z+Mw)-g(H)B_i(z)
          -g'(H)B_i(z)(H'-H)
       >=g(H)B_i(z) f_H(a(w)).                           (D15)

Thus D11 applies to the FULL original row and the same actual
height source. There is no copy-row subtraction inside D15,
and no changed law or independent receiving-height choice.

For the hard-cap observer, HHD36 supplies for any r in
(max(1,sigma),2)

    c_h<=C h^(-r/sigma),
    h^(1/sigma)|zeta|
       <=C E_(beta_i J_h/B_i)[S(Z)],
    S(Z)=1+log(2+|Z|),                                  (D16)

where Z is the normalized observation noise. The second estimate
is HLS32's actual logarithmic score bound, followed by conditional
Jensen. All constants retain the fixed hard-cap amplitude and cap.
Under its own normalized noise law,

    E exp[exp(S/C)]<=C.                                 (D17)

The same original source/output base, weighted by
w_i=g(H)beta_i(Y)<=1, has total weight equal to the Brier overlap D.
Its unweighted base mass is m. Put

    L=1+log(m/D)>=1.                                    (D18)

For every 0<a<1 the Euler/Jensen calculation gives

    sum_i integral w_i Q^a<=C_a D L^a,                   (D19)

using D4 and concavity of w[1+log(1/w)]^a. Also, for every
fixed j>0, truncating the double-exponential tail in D17 gives

    sum_i integral w_i S^j
       <=C_j D[1+log(1+L)]^j.                           (D20)

For a direct proof, choose the truncation R of order
1+log log(Cm/D). The contribution below R is at most D R^j;
the unweighted tail contribution is at most m E[S^j 1_(S>R)],
which D17 makes at most C_j D after a structural adjustment of R.
The height dependence of w_i does not change the own-noise bound.

## 5. The integrated negative physical cost is sublinear in L

One convenient uniform consequence of D11 and D16--D20 is

    sum_i integral g(H)B_i(z) L_k f_H(log B_i ratio)
       >=-(C/h) D L^(1-sigma/(2r)).                      (D21)

Here the left side denotes the original-row jump remainder from
D15; the shorthand L_k is applied to the displayed mark function,
not to the physical law. Constants are independent of epsilon.

For the curvature term use

    Q^(1-sigma/r)log Q<=C Q^(1-sigma/(2r))

and D19. For clarity, the score-height product can be paid as
follows without an unjustified conditional Jensen when sigma<1.
Set

    a=(1-sigma)_+ +min(sigma,1)/4 <1,
    gamma=(1-a)/2.

Then Q^(1-sigma)log Q<=C Q^a. On the sending measure
gB_i of total mass D, apply Holder with exponents
1/(1-gamma) and 1/gamma. The height exponent
a/(1-gamma)=2a/(1+a) is below 1, so D19 applies. The score
moment exponent sigma/gamma is greater than 1, so the
conditional score expectation in D16 can be passed to its
kernel by ordinary Jensen, followed by D20. This gives

    score cost <=(C/h)D L^a[1+log(1+L)]^sigma.             (D22)

For sigma<1 this is bounded by (C/h)D L^(1-sigma/2);
for sigma>=1 it is bounded by (C/h)D L^(1/2).
Since r>max(1,sigma), both are bounded by the right side
of D21. This proves the claimed sublinear log-risk exponent.

The original physical height source obeys, separately,

    A sum_i integral b(H)g(H)beta_i
       <=C epsilon A D L.                              (D23)

It is a physical-time term, with its actual negative sign in
the live balance. It has not been absorbed into the h^(-1)
copy clock.

## 6. What this says about an exact causal copy clock

For the hard-cap CBF kernel, the exact identity is

    B_h J_h=partial_h J_h-v_noise.grad_x J_h,

up to the declared reflected-coordinate convention. Kinetic
scaling and HLS give

    |B_h J_h|/J_h
       <=(C/h)[1+|Z|log(2+|Z|)].                         (D24)

Bounded jumps give an exponential moment of the envelope on
the right under its own normalized law. One way to verify it
is the bounded-jump Chernoff bound
P(|Z|>R)<=C exp[-c R log(2+R)]; the cumulant is at most an
exponential in the tilt, so a logarithmic tilt proves this
tail for each coordinate and then for the Euclidean norm.
The entropy inequality for weights w_i<=1 of total mass D
therefore gives the useful clock

    |copy current|<=(C/h)D L,                            (D25)

with C independent of epsilon. `/root` independently reconstructed
this calculation during the derivation. The sign in the exact
current, its physical transport cancellation, and the actual
rectangle/initial/exiting faces must still be kept in a closing
argument. D21 does not replace those interfaces.

## 7. The failed arbitrary-epsilon fine comparison

It is tempting to combine D21/D25 with the fact that

    g(H)<=C exp[-exp(1+epsilon H)]

and choose epsilon arbitrarily large. Coarse weighted overlap
is indeed strictly positive for any fixed epsilon when both
actual cohorts have positive finite-height mass. However the
native fine face also contains the actual observation noise.

Suppose native own-height sublevel sets are separated by
c exp(-C_0 M), and the relevant observation distance has
width h^alpha. Here alpha=1/sigma for full Euclidean phase
distance; a separately proved spatial-only separation would
have alpha=1+1/sigma. With M=k log(1/h), the classifier bound
has TWO terms of respective forms

    exp[-c h^(-epsilon k)],
    exp[-c h^(-(alpha-C_0 k)) log(1/h)],
    0<k<alpha/C_0.                                     (D26)

Thus its available power in the exponential growth of L is
at most

    min(epsilon k,alpha-C_0 k)
       <=alpha epsilon/(epsilon+C_0)<alpha.             (D27)

It cannot be made arbitrarily large by increasing epsilon.
A structural coefficient in D25 may exceed this cap. Hence
D21/D25 alone do not contradict the native fine bound.

There is also a useful structural check: D11 and D21 used
only the upper row bound Lambda. An argument purporting to
deduce kinetic communication from just these negative estimates
would apply equally to pure transport after setting the row
to zero. The missing lower-ellipticity mechanism cannot be
supplied by changing the height weight alone.

The surviving result is the exact logarithmic conjugate and
the full original-law sublinear negative cost D21. A successful
continuation must gain a sharper same-prior copy comparison or
a positive original-row contribution, preserving the native
noise face and every actual source/trace condition.

## Exact provenance

- WTA36, `particle_weibull_tail_height_affine_coercivity.md`, blob
  `b2871c04fcbef90f07a5fa9b5b36f5c694d55e43`, supplies the
  tail-integral conjugate template. This note replaces its power
  inverse derivative by a logarithmic inverse derivative.
- WNC36, `particle_weibull_nonaffine_original_row_cost.md`, blob
  `6a6f7d885c48c8fb4185272a5f4b9380f4d5afb9`, supplies the
  frozen-convolution Jensen comparison and true-receiver identity.
- HHD36, `particle_hardcap_hessian_decay_and_holder_score.md`, blob
  `6c2c71442085f65e08840812a61c60ee935cc464`, with independent
  audit `../audits/direct_audit_hardcap_hessian_decay.md`, blob
  `3f0015fa819dc5cfb58f058dd3e896d74970be8d`.
- CBF32/HLS32 exact inputs and audits are identified in HHD36 and
  were read in full before this derivation.
- `/root` independently derived D24--D25; `/root/contact_current`
  independently identified the fine-noise cap D26--D27 as this
  author was checking the same obstruction. Those contributions
  are recorded as provenance, not an audit of the full note.

