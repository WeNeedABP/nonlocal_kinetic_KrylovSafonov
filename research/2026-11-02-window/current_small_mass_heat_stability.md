# Small-mass recent additions have entropy-sized Gaussian heat costs

Date: 2026-11-02. Author: /root/signed_current.
Status: written auxiliary proof, self-checked; root audit identified and
repaired the infinite-Fisher qualification below; independent audit requested.
This extends bounded-ratio recent-addition stability to a small mass with a
possibly large ratio cap. It does not establish the fine physical current
criterion or the target Holder estimate.

## SMH1. Setting and conclusion

Let mu, nu and beta be finite nonnegative measures on R^k. Their masses are
M>0, N>=0 and 0<B<=M+N. Let gamma_Sigma denote the centered Gaussian with
COVARIANCE Sigma (so covariance q e e^T has generator (1/2)partial_e^2).
Let Sigma be positive definite and set

    m=mu*gamma_Sigma, n=nu*gamma_Sigma, b=beta*gamma_Sigma,
    Q=M+N, p=m+n,
    D_b=KL((b/B)dy || (m/M)dy)<infinity,
    A=e^T Sigma^(-1)e

for a fixed direction e. Further common independent convolution may be
absorbed in the latent measures. Define

    F(m,n)=int [(m+n)log((m+n)/m)-n],
    j_e(m,n)=(m+n)|partial_e log((m+n)/m)|^2,
    J_e(m,n)=int j_e(m,n),
    V=B[D_b+log((Q+B)/M)],
    W=B[1+D_b+log(Q/B)].

Then V>=0, W>0 and, with a numerical constant C,

    |Delta J_e| <= C A W,                          (SMH1)
    Delta J_e:=int [j_e(m,n+b)-j_e(m,n)].
    0 <= F(m,n+b)-F(m,n) <= V.                    (SMH2)

The integral defining Delta J_e is ABSOLUTELY convergent by SMH7--9.
It equals J_e(m,n+b)-J_e(m,n) whenever these individual terms are finite.
Without a recent cap they may both be infinite; no subtraction of such
infinities is intended. Actual finite-cap applications have finite J by GRF.
The individual F terms in SMH2 can first be defined under a finite recent
cap; the nonnegative difference also has its direct finite integral below.
No bound on the ratio n/m is used in SMH1. If beta<=K mu then
D_b<=log(KM/B). In particular it is the mass times this logarithm,
not K times the old mass, that enters SMH1.

Let T_q add common Gaussian covariance q e e^T and write

    L_q(m,n)=F(m,n)-F(T_q m,T_q n).

Whenever these losses are finite (in particular under finite latent caps),

    |L_q(m,n+b)-L_q(m,n)| <= min(C q A W,V).       (SMH3)

Consequently for 0<alpha<1,

    int_0^infinity |Delta L_q| dq/q^(1+alpha)
       <= (C A W)^alpha V^(1-alpha)
                                      /[alpha(1-alpha)]. (SMH4)

The left side is zero if V=0. A finite upper-q cutoff only decreases it.
Constants from a covariance convention tau q can be inserted by replacing
A by tau A.

## SMH2. A Gaussian score bound on a small subpopulation

For any finite Gaussian convolution p of mass Q, let w satisfy 0<=w<=p
and let W0=int w<=B<=Q. The Gaussian score identity gives

    int (p/Q) exp((partial_e log p)^2/(4A)) <= sqrt(2).

Indeed partial_e log p is the conditional mean of a centered Gaussian
score with variance A, and exp(z^2/(4A)) is convex. The entropy variational
inequality applied to the probability w/W0 and p/Q therefore gives

    int w (partial_e log p)^2
       <=4 A W0[log(Q/W0)+(1/2)log 2]
       <=4 A B[1+log(Q/B)].                        (SMH5)

For W0=0 the integral is zero. The final inequality uses that
z[1+log(Q/z)] is increasing for 0<z<=Q. This proof needs neither a
moment assumption on the latent measure nor a pointwise score bound.

The ordinary Gaussian Fisher bound is

    int b (partial_e log b)^2 <= B A.              (SMH6)

## SMH3. Exact mixture Fisher decomposition

For positive densities a,c write
I_e(a||c)=int a|partial_e log(a/c)|^2. Direct weighted variance gives

    Delta J_e
       = I_e(b||m)-K_e(p,b),                      (SMH7)

where

    K_e(p,b)=int [p b/(p+b)]
                          |partial_e log p-partial_e log b|^2 >=0.

The identity holds pointwise for their Fisher DENSITIES, and the right
side is integrable by SMH8--9. It follows by expanding the three squares, using
partial log(p+b)=(p partial log p+b partial log b)/(p+b).
There is no simultaneous convexity assertion about J.

The entropy-paid Gaussian relative-score argument of GRF1 gives

    I_e(b||m)<=8 B A(1+D_b).                       (SMH8)

For completeness, lift b/B through the OLD Gaussian posterior. Its
relative entropy against the original old-prior/noise joint law is D_b.
The Gaussian exponential moment bounds the old score's second moment by
4 A[D_b+(1/2)log2]; ordinary Fisher controls the new score. The square
inequality proves SMH8.

Since p b/(p+b)<=min(p,b), SMH5--6 give

    K_e(p,b)
       <=2 int min(p,b)[(partial log p)^2+(partial log b)^2]
       <=C B A[1+log(Q/B)].                        (SMH9)

Combining SMH7--9 proves SMH1. The small-subpopulation estimate is what
prevents the large mass Q from replacing B in this bound.

## SMH4. Exact entropy decomposition and heat integration

Put

    Mix(p,b)=int [(p+b)log(p+b)-p log p-b log b].

Then, with 0 log 0=0,

    F(m,n+b)-F(m,n)
       = int b log(b/m)+Mix(p,b)-B.               (SMH10)

The entropy of a binary mixture is bounded by the entropy of its masses:

    Mix(p,b)
       <=Q log(1+B/Q)+B log(1+Q/B).

This follows from Jensen for the binary entropy, or from the
nonnegativity of the relative entropies of p/Q and b/B against
(p+b)/(Q+B). Since Q log(1+B/Q)<=B and
int b log(b/m)=B D_b+B log(B/M), SMH10 is at most

    B[D_b+log((Q+B)/M)]=V.

Nonnegativity follows directly from monotonicity of F in n. This proves
SMH2. Its direct difference is finite even if the separate original
entropies are not, though the heat-loss assertion is stated only when
the losses themselves are defined.

Along common extra heat, D_b decreases by data processing. All masses
remain fixed and e^T(Sigma+q ee^T)^(-1)e<=A. Hence SMH1 holds along the
entire heat path with its original right side. The relative de Bruijn
identity has derivative -J_e/2 for F, so integrating the Fisher difference
gives the small-q bound in SMH3. The old and new entropy addition defects
both belong to [0,V], giving its large-q bound. Integrating this minimum
at q=V/(C A W) yields SMH4.

All score bounds are finite. The integration identities can be proved
first for compact latent approximations and positive densities and
passed with these displayed bounds; alternatively finite recent caps
give finite relative entropy and the common Gaussian de Bruijn identity
used in GRF4. No subtraction of uncontrolled infinite heat losses is used.

## SMH5. Application to the exact logarithmic age corrections

Use the SAME source, old population and age family in LAM1--3:

    H=log(1/h), ell=h^theta, 0<theta<1,
    U=(1/H) int_ell^1 exp(-ell/a)n_a da/a.

The actual past terminal numerator and coarse numerator are

    P_(h,ell)=U+b_young,    theta n_[ell]=U+b_old,

with

    B_young,B_old<=C/H,
    b_young,b_old<=C m/(ell H).

Take the actual old mass in a fixed positive bounded interval and the
recent mass bounded above, as holds for the count-flag old weight G>=1
and bounded accepted source rate. For every common observation,
D_b<=log(C M/(ell H B)). For B<=C/H, elementary monotonicity of
B log(C'/B) yields, uniformly in small h,

    V+W <= C_theta.

For example B log(1/ell)<=C theta, while
B[1+log(1/(H B))]+B log(1/B)=O((1+log H)/H).
The argument is uniform if the lag used in exp(-lag/a) ranges in
[ell,2ell], retaining the SAME coarse cutoff ell and theta.

Apply SMH4 separately to b_young and b_old with the common core U.
Under the independent full future Gaussian Gram of lag comparable to ell,
the audited inverse-Gram bound E A^alpha<=C/ell gives

    E int |L_q(m,P_(h,lag))-L_q(m,theta n_[ell])|
                            dq/q^(1+alpha) <= C_theta/ell. (SMH11)

This comparison is uniform in arbitrarily fine additional spatial blur.
Its constants are independent of a latent recent cap for U. The Gaussian
Gram must be independent of the latent physical/actual-clock priors, and
its infinite small-q limit must precede removal of temporary Gaussian
regularization, exactly as in DHC10.

The bounded future recent addition and the theta attenuation have their
existing DHC19--20 payments C/ell. The old Doob denominator addition has
its DHC23 entropy payment C[1+log(1/ell)], since its amplitude is O(ell)
and the terminal-past ratio cap is O(1/(ell H)). Thus the SAME observation
also has

    E int |L_q(m_D,n_D,[h])-theta L_q(m,n_[ell])|
                             dq/q^(1+alpha) <= C_theta/ell. (SMH12)

Here n_D,[h] includes the ACTUAL bounded conditional future compensator,
not a frozen source. For each extra AUXILIARY Gaussian atom that whole
prior is fixed; its actual future-clock dependence remains intact.

## Scope and next dependency

SMH11--12 pay common-heat differences for the actual logarithmic age
comparison. They do not pay a Student shear current by themselves.
LAM7 remains a same-observation VALUE relation. Its chronological
weighted death cannot be replaced by a scalar rate. A possible useful
next step is a fixed-terminal, lag-strip current comparison: bounded
value defects can be differentiated in the current variable after a
two-dimensional test, avoiding an unsupported moving-terminal derivative.
Such a step must explicitly retain the coarse physical source/death,
the actual Palm energy and both strip faces.

Exact inspected sources:
- root_gaussian_relative_fisher.md, blob 6d6c95090cd7f337b8019e4211a3d5590203975f.
- stable_diagnostic_doob_heat_convex_comparison.md, current retrieved source.
- stable_diagnostic_log_age_mixture_renormalization.md,
  blob 057dc61ada6991415f8614c9bda68db20d20949e.
All three are in research/2026-11-01-window/.

## SMH6. The removal direction has a strictly smaller, cap-free cost

SMH7 has the asymmetric consequences

    Delta J_e <= I_e(b||m) <= C A B(1+D_b),
    Delta J_e >=-K_e(p,b) >=-C A B[1+log(Q/B)].       (SMH13)

The lower bound does not involve D_b or the ratio of b to the old measure.
For finite entropy losses, the corresponding LARGE-q lower bound is
also independent of D_b. In SMH10 the relative-entropy b term loses a
nonnegative amount under common heat, whereas Mix(p,b) increases by
data processing for the binary population label. Its possible increase
is at most its mass entropy

    Q log(1+B/Q)+B log(1+Q/B)
       <=C B[1+log(Q/B)].

Consequently, along the same common Gaussian observation,

    L_q(m,n+b)-L_q(m,n)
       >=-C B[1+log(Q/B)]min(q A,1).               (SMH14)

For a removal b, this says

    L_q(m,n) <= L_q(m,n+b)
                  +C B[1+log(Q/B)]min(q A,1).     (SMH15)

The required finite-loss hypotheses still apply; actual finite latent
caps supply them. The finite Fisher-increment qualification from SMH1
also remains in force.

## SMH7. The actual shifted age kernel provides the needed prior order

There is a stronger relation than the two-addition decomposition in
SMH5. With ell=h^theta, H=log(1/h), and l>=ell/(1-ell), every u>=0 obeys

    k_h(u+l) <= theta k_ell(u).                    (SMH16)

To prove it, put a=1/ell-1. For u>0,

    theta k_ell(u)
       =exp(-u)[1-exp(-a u)]/(H u)
       >=exp(-u)/[H(u+1/a)].

Here 1-exp(-z)>=z/(1+z), which follows from exp(z)>=1+z.
On the other hand

    k_h(u+l)<=exp(-u)/[H(u+l)].

The prescribed inequality l>=1/a proves SMH16; u=0 follows by the
continuous limits. This argument does not discard the upper age cutoff
at one. For ell<=1/3, every l in [3ell/2,2ell] is admissible.

Apply SMH16 to the SAME nonnegative actual path birth weights. Then

    P_(h,l)=theta n_[ell]-b_l,   b_l>=0.            (SMH17)

The old LAM decomposition, now interpreted as a difference, gives

    B_l=mass(b_l)<=C/H.

The same order holds after every common observation, with all actual
source history retained. It is stronger than a comparison of masses or
an entropy-value approximation.

Using SMH15 with b=b_l and any common positive recent addition beta,
the fixed-old convexity of common heat loss, and then the full
independent Gram gives

 E int [ L_q(m,P_(h,l)+beta)-L_q(m,theta n_[ell]+beta) ]
                                     dq/q^(1+alpha)
       <= C log(H)/(H ell).                       (SMH18)

The left side is a SIGNED integral, bounded from above; the proof in
fact bounds its positive part. Since the correction's mass can be
smaller than C/H, use monotonicity of B[1+log(Q/B)] on B<=Q rather
than substituting its upper mass inside a negative logarithm.

For the ACTUAL bounded future remainder, LAM14 gives

    beta<=a_*[1-theta+C/H]m.

If (1-theta)H is bounded below by a positive constant, fixed-old
convexity therefore yields

 L_q(m,theta n_[ell]+beta)
    <=theta L_q(m,n_[ell])
       +(1-theta)L_q(m,beta/(1-theta)).

The last numerator has a uniformly bounded ratio. DHC's bounded-ratio
full-Gram estimate pays it by C(1-theta)/ell. The final old Doob
addition has its entropy-paid heat cost C[1+log(1/ell)].
Combining these facts proves the one-sided actual comparison

 E int L_q(m_D,n_D,[h]) dq/q^(1+alpha)
    <=theta E int L_q(m,n_[ell]) dq/q^(1+alpha)
       +C [(1-theta)+log(H)/H]/ell
       +C[1+log(1/ell)].                          (SMH19)

This holds for vertical or terminal-tilted directions in the
independent kinetic Gram cone, at l in [3ell/2,2ell]. It is uniform
in fine spatial base blur. Fixed theta is one admissible case;
theta depending on h is allowed while ell<1/3 and
(1-theta)H stays bounded below, with the explicitly stated constants.

SMH19 is an UPPER heat comparison. The current-side identity LSC5
contains the NEGATIVE vertical heat difference, so this direction
cannot simply be inserted there as an upper current bound. The
terminal-side chronology and both entropy faces must be retained in
any use of the smaller signed removal error.

## SMH8. The logarithm in the general removal estimate is necessary

This is a STATIC Gaussian calibration, not an actual kinetic source law.
It prevents replacing the small-subpopulation logarithm by a mass-only
bound for arbitrary latent priors.

Use one-dimensional covariance one. For d tending to infinity put

    B=exp(-d^2/2), zeta=exp(-d^4),
    mu=delta_(3d)+B delta_d+zeta delta_0,
    nu=delta_0, beta=B delta_d.

Thus beta<=mu, nu<=zeta^(-1)mu, M tends to one and N=1.
All individual Fisher quantities are finite. Let m,n,b denote their
Gaussian convolutions. Then

    [J(m,n+b)-J(m,n)]/[B log(1/B)] -> -1.          (SMH20)

To verify it, use the exact decomposition SMH7. Under the b population
write x=d+y with y standard Gaussian. Its old denominator at every
fixed y is dominated by the B atom at d, so its old relative score
tends to zero after division by d. More quantitatively, on |y|<=d/4
the ratio of the atom at 3d to the B atom is at most exp(-d^2), and
the ratio of the zeta atom is at most exp(-d^4+d^2/4). Every old
score difference is bounded by 3d, while the omitted Gaussian tail
is at most C exp(-c d^2). Hence

    I(b||m)=o(B d^2).

For p=m+n, at each fixed y the far old atom and zeta atom are negligible.
Write r=exp(-d y), the ratio n/b. The mixture Fisher integrand divided
by b d^2 tends, before the d limit, to

    r^2/[(1+r)(2+r)].

It tends to 1 for y<0 and 0 for y>0. Its exact counterpart is bounded
by 9 because p b/(p+b)<=b and all component mean differences are at
most 3d. Dominated convergence gives

    K(p,b)/(B d^2) -> 1/2.

Since log(1/B)=d^2/2, SMH7 proves SMH20. Thus the factor
B log(1/B) in the lower Fisher/removal direction is sharp in its
dependence on a small B at bounded old/recent masses. Any improvement
for the ACTUAL age correction must use its additional source structure.


