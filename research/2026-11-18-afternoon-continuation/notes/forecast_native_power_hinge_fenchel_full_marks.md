# Native power hinges: an exact full-mark Fenchel current and a uniform fast-tail mixture bound

Date: 2026-11-18 UTC. Author: /root/forecast_energy.
Identifier: **FNH30**, version 1.
Status: proposed complete auxiliary algebra and full-mark estimates, with
explicit assumptions. Independent audit requested. No complete native
time/scale closure and no unrestricted Holder theorem are claimed.

This note was preserved directly as a GitHub blob after the execution
filesystem became unavailable. The fixed active deadline remains
2026-11-18 22:15:50 UTC.

## 1. The loss and its exact scalar inequality

Fix an interval length b>0, a positive normalization delta, and a power q>2.
For a decision a in a fixed compact set A, put

    ell_a(w)=delta^(-q) dist(w,[a,a+b])^q
            =delta^(-q)[(a-w)_+^q+(w-a-b)_+^q].       (FNH1)

Multiplication of every loss by any fixed positive normalization is allowed.
All powers and decisions are fixed while taking a physical time derivative.
In particular q may depend on an outer sharpness parameter alpha, but is not
differentiated in physical time.

For every w,w' in R and every r>0,

    r ell_a(w')-ell_a(w)-ell_a'(w)(w'-w)
       >=(q-1)ell_a(w)[1-r^(-1/(q-1))].             (FNH2)

If w lies in the decision interval, the right side and tangent vanish, and
the assertion is positivity. If w<a, set x=a-w>0. Dropping the nonnegative
opposite hinge reduces the minimization over w' to

    inf_(x' in R) { r (x'_+)^q-q x^(q-1)x'
                                    +(q-1)x^q }.

Its minimum is attained at x'=x r^(-1/(q-1)) and is
(q-1)x^q[1-r^(-1/(q-1))]. The upper hinge is identical after reflection.
This proves FNH2, including receivers on the opposite branch or outside the
original range. No receiving value is clipped or independently chosen in
the actual application.

## 2. Keep the original material tangent and every receiver together

Let Z_t=(X_t,V_t) be one actual kinetic law with even predictable row
c(t,Z_t,w) in [lambda,Lambda] against nu(dw)=c_sigma |w|^(-d-sigma)dw.
A latent history may be carried on the original measure. Suppose one actual
classical raw label W satisfies

    (T+L_c)W=e                                           (FNH3)

on the live population, where T=partial_t+v.grad_x and e is retained.
The following identity also applies with a specified nonzero native drift;
that drift is included in e and is not discarded.

For a positive smooth observation G(t,y,z), hold the CURRENT output decision
a=a(t,y) fixed while the physical generator acts. The exact product identity
is

    (T+L_c)[G ell_a(W)]
      =ell_a(W) T G +G ell_a'(W)e
       +integral [G' ell_a(W')-G ell_a(W)
                             -G ell_a'(W)(W'-W)] c nu. (FNH4)

Here G'=G(t,y,z+(0,w)) and W'=W(t,z+(0,w)) are the true receiving
values. FNH2, with r=G'/G, gives the pointwise lower bound

    (T+L_c)[G ell_a(W)]
       >=G ell_a(W) [T G/G-(q-1)L_c Psi/Psi]
                               +G ell_a'(W)e,          (FNH5)

where

    Psi(t,y,z)=G(t,y,z)^(-1/(q-1)).                     (FNH6)

Thus the adverse coefficient/cross term is not estimated separately. The
original raw material tangent and the complete receiving gain have already
been combined. Formula FNH5 spends this particular convexity reserve once.

At finite mark annuli this is an ordinary identity and inequality. Full-mark
passage below is legitimate whenever the specified tail moments make the
individual native quantities finite; otherwise the inequality is only
asserted in a common truncated limit with its nonnegative surplus retained.

## 3. An original-row bound for a fixed polynomial-tail observation

Take a fixed prospective horizon T_* and remaining age r=T_*-t. In the
future free chart

    Xi_t=(X_t+r V_t,V_t),                              (FNH7)

the deterministic kinetic drift cancels, and a physical mark w changes Xi by

    D_r w=(r w,w).

Let S_r=diag(r^(1+1/sigma) I_d,r^(1/sigma) I_d), n=2d, and

    G_r(y-Xi)=det(S_r)^(-1) k(S_r^(-1)(y-Xi)).          (FNH8)

For example choose k(z)=C_m(1+|z|^2)^(-m), with m>n/2.
Its first and second logarithmic derivatives are bounded; its translation
ratio is at most C(1+|h|)^(2m). Since

    S_r^(-1)D_r w=r^(-1/sigma)(w,w),

the physical normalized mark size is eta=r^(-1/sigma)|w|.

Choose q so large that

    2m/(q-1)<sigma.                                   (FNH9)

The actual even-row generator then satisfies

    (q-1) L_c Psi/Psi <= C_(d,sigma,m,q) Lambda/r.     (FNH10)

Here and below the harmless stable normalization is included in C.

Proof at small marks: write theta=1/(q-1). The two normalized translates of
Psi/Psi have bounded second derivative, relative to their center value,
because

    D^2 exp(-theta log k)
       =exp(-theta log k)
              [-theta D^2 log k+theta^2 Dlog k tensor Dlog k].

On eta<=1 the corresponding relative constants are uniform. Pairing the
even marks cancels the linear term. Multiplication by q-1 leaves a bound
C eta^2, integrable because sigma<2.

At eta>=1, the polynomial shift ratio bounds Psi'/Psi by
C^theta(1+eta)^(2m theta). Its positive paired increment is integrable by
FNH9. Upper-bounding the positive part by Lambda is valid for every original
measurable even row. This proves FNH10.

The same explicit kernel also has

    |partial_r G_r|<=C_(d,sigma,m) G_r/r,              (FNH11)

since each scaled coordinate times its logarithmic derivative is bounded.
In the free chart T G=-partial_r G_r. Combining FNH5, FNH10 and FNH11 gives

    (T+L_c)[G_r ell_a(W)]
       >=-C G_r ell_a(W)/r+G_r ell_a'(W)e.             (FNH12)

This is a genuine full-mark relative current for the powered interval loss.
The constant is structural once m,q are fixed.

The same conclusion holds for any positive kernel having the three declared
bounds: bounded first/second logarithmic derivatives, a polynomial shift
ratio with exponent M<(q-1)sigma, and the relative dilation bound FNH11.
No symmetry between source and receiver coefficients is used.

## 4. Bayes minimization, outer power and true sinks

For the same actual live measure define

    Q_a(t,y)=integral G_r(y-Xi(z)) ell_a(W(t,z)) mu_t(dz),
    B(t,y)=inf_(a in A) Q_a(t,y),
    E(t)=integral rho(y)^(1-p)[B(t,y)+epsilon rho(y)]^p dy, (FNH13)

where 0<p<1, epsilon>0, and rho is a fixed positive probability density.
The decision set, reference and padding do not change the original law.
Usual smooth envelopes, or the ordinary envelope theorem at a unique
minimizer followed by approximation, retain the derivative at a CURRENT
minimizing decision. That derivative has nonnegative multiplier

    beta=p rho^(1-p)(B+epsilon rho)^(p-1)
                                       <=p epsilon^(p-1). (FNH14)

Since beta B<=p rho^(1-p)(B+epsilon rho)^p, FNH12 implies

    dE >=-(Cp/r)E dt -dS-dD,                         (FNH15)

provided the following actual errors are included. The source debit may be
taken to satisfy

    dS <=p epsilon^(p-1)
          integral sup_(a in A)|ell_a'(W)| |e| dmu_t dt. (FNH16)

The true finite-removal secant at a real killing measure K is nonnegative
and, by the same uniform padded Lipschitz bound, obeys

    dD <=p epsilon^(p-1)
          integral sup_(a in A)ell_a(W_receiver) dK.  (FNH17)

The receiving observation integrates to one. Its phase and raw label in
FNH17 are the genuine receiving state, including overshoots. These displays
are sufficient upper bounds; they do not replace the true source or secant.

Every physical-time endpoint is retained when integrating FNH15. With
gamma=Cp and r_f>0, for one horizon the inequality is

    r_f^(-gamma) E(T_*-r_f)
       >=T_*^(-gamma) E(0)
          -integral_0^(T_*-r_f) r^(-gamma) d(S+D).    (FNH18)

No vanishing bound for S,D is asserted here. If they arise from the native
sharp-failure construction, its actual range, moment, source and receiving
lemmas have to be rechecked for THIS q-th power loss.

## 5. Why the fixed polynomial kernel does not close the problem

A large power q repairs the instantaneous material/receiver algebra, but a
fixed polynomial observation has a real fine-face floor. That floor cannot
be replaced by the fast-tail Gaussian estimate of HGC28.

A simple static calibration already shows the issue. In one observation
coordinate let k_h(y)=h^(-1) C_m(1+(y/h)^2)^(-m), and observe two equal point
masses carrying labels 0 and 1 at locations 0 and 1. Take interval length
1-delta and decisions a in [0,delta]. Writing P0,P1 for their two observed
densities, the exact minimized power loss is

    B_q=[P0^(-1/(q-1))+P1^(-1/(q-1))]^(1-q),         (FNH19)

up to the chosen fixed normalization. On y in [1/3,2/3],
P0 and P1 are comparable to h^(2m-1); hence

    B_q(y) >=c_(m,q) h^(2m-1).                       (FNH20)

Any positive fixed reference on that interval gives an outer-power fine
floor of order h^(p(2m-1)). At those outputs the dilation logarithmic
derivative itself is (2m-1)/h+o(1/h). Therefore the proof using the absolute
relative bound FNH11 pays at least the same tail exponent. Enlarging m or q
does not turn that particular argument into a strict coarse/fine
contradiction.

This calibration is not a native future-strip counterexample. It identifies
the exact missing step in the claimed proof strategy. For a stable
observation, the corresponding one-large-observation-jump floor is likewise
real and must be paid using additional native information if that route is
used.

## 6. A uniform full-mark estimate for fast-plus-polynomial mixtures

There is a stronger, useful mark estimate that separates the full-mark
problem from the auxiliary-flow problem.

Fix 0<a<min(1,sigma), m>n/2, and normalized smooth kernels

    g(z)=C_a exp[-(1+|z|^2)^(a/2)],
    j(z)=C_m(1+|z|^2)^(-m),
    k_epsilon=(g+epsilon j)/(1+epsilon),  0<epsilon<=1/2. (FNH21)

Use the same kinetic scaling FNH8 with this k_epsilon, and put
A_epsilon=log(1/epsilon). There are structural constants C0,C1 such that if

    q-1 >= C0(1+A_epsilon),
    q-1 >= 2(2m)/(sigma-a),                          (FNH22)

then for EVERY actual even row in [lambda,Lambda],

    (q-1)L_c [G_r^(-1/(q-1))] / G_r^(-1/(q-1))
                                    <=C1 Lambda/r.  (FNH23)

The constant C1 is independent of epsilon and q. This retains the exact
native receiver/material combination FNH5. It is not merely a bound on a
frozen label.

Here is a complete proof. Both g and j have bounded first and second
logarithmic derivatives, and their first and second relative derivatives
are bounded. Positive mixtures inherit these relative derivative bounds,
uniformly in epsilon; the formula for a logarithmic Hessian then gives
uniform logarithmic derivative bounds too.

For |h|>=1 their shift ratios obey

    |log(k_epsilon(z)/k_epsilon(z+h))|<=C |h|^a.     (FNH24)

For g this follows from the a-Hölder bound for
z -> (1+|z|^2)^(a/2); for j use its polynomial shift ratio and
log(1+|h|)<=C_a |h|^a. If each positive summand has a ratio bound, their
positive sum has the same bound.

Also g/j is globally bounded. Consequently the one-sided ratio has the
second bound

    k_epsilon(z)/k_epsilon(z+h)
          <=C epsilon^(-1)(1+|h|)^(2m).             (FNH25)

Let l be the positive part of this log-ratio and theta=1/(q-1). FNH24--25
give, for |h|>=1,

    (q-1)(exp(theta l)-1)
       <=l exp(theta l)
       <=C |h|^a exp(theta[A_epsilon+C])
                                      (1+|h|)^(2m theta)
       <=C |h|^(a+(sigma-a)/2).                    (FNH26)

The last power is strictly below sigma. It is uniformly integrable against
the normalized stable tail. For |h|<=1, use the uniform first/second
logarithmic derivative bounds and the even pairing exactly as in section 3.
The bound is C|h|^2, uniform in theta<=1. Rescale h=(w,w)/r^(1/sigma)
and multiply by the upper row bound. This proves FNH23.

Thus a small polynomial component can make every genuine stable mark legal,
while a growing power q can prevent an exploding mark-cost constant. This
is the positive result of the mixture construction.

## 7. The auxiliary dilation term is still unpaid

For FNH21 the pointwise bound FNH11 is NOT uniform as epsilon tends to zero.
In the fast part,

    |r partial_r log G_r|

contains a scaled-coordinate factor of order |z|^a. It can grow up to an
epsilon-dependent transition scale before the polynomial component takes
over. FNH23 does not remove this term.

Nor may one replace the actual Bayes envelope B=inf_a Q_a by one fixed
convolution in a prior-Fisher identity. Its active decision depends on
the output. In a smooth scalar decision region, differentiating the
envelope introduces the real correction

    D_y^2 B
      =D_y^2 Q_a
         -(D_y partial_a Q_a)^2/(partial_a^2 Q_a),    (FNH27)

with the corresponding matrix form in several output coordinates.
At nonsmooth switches there are additional envelope curvature measures.
These are not zero because all Q_a share a kernel.

A direct separated-point calibration gives the same warning: a fast-kernel
overlap can be exponentially small in a scaled separation R, while its
dilation derivative divided by that overlap grows as a positive power of R.
A universal bound for the auxiliary current by C E/r, independent of the
prior, is therefore not established by fixed-prior Fisher control.

The exact sufficient kernel expression, before integration and without any
decision omission, is

    T G/G-(q-1)L_c(G^(-1/(q-1)))/G^(-1/(q-1)).        (FNH28)

For the prospective-horizon chart it equals

    (q-1)[partial_r Psi-L_c Psi]/Psi.

FNH23 controls its second term. A positive result must control the COMPLETE
first term on the actual native risk, or use actual near-bit history and
receiver work to pay the surplus. No arbitrary-prior replacement is allowed.

## 8. Native growth and tail checks required for a continuation

One possible tentative schedule is epsilon=L^(-b), q of order log L, and
delta of order alpha log L, with L=log(1/alpha). FNH22 then holds for fixed
structural constants. A fixed normalization 2^(q-1) makes the two equally
weighted bit losses have order-one coarse risk. The normalization itself
grows polynomially in L and must appear in every source and receiving bound.

This schedule is NOT certified. For actual raw tails, one needs at least the
appropriate q-th overshoot estimates at the fixed-alpha classical stage;
a generic q-th raw power is not covered by EQT28's quadratic continuation.
For a sharp polynomial envelope, q alpha<sigma (or the available smaller
moment exponent) is a relevant integrability condition. It holds eventually
for q=O(log L), but constants and receiving moments still require proof.

The coarse near-bit error is amplified by q, so its natural dimensionless
quantity is q alpha/delta. Fine calibration must keep the true polynomial
mixture floor epsilon and the loss normalization. The sources, live drift,
real gray/box receiving secants, both time faces, and the native selection
law must all be checked before any Holder conclusion.

## 9. Relation to archived obstructions

MPT26 v2, f0ef3f32cfd9d6534d6c7a553c7871981e34f38e, rules out a positive
all-mark coefficient-potential telescope even on an actual stationary law.
FNH5 does not assert such a telescope: it retains the signed native material
tangent and the true receiving loss in one Fenchel inequality.

FIO28 v2, fddcd199f420b58d49f1ab9012341705d14391e5, and CTI28 v2,
7f07a0a13f5fae3db010d87f0e8ee8cde3207d83, rule out broader instantaneous
Gaussian interval-current claims. The fixed polynomial-kernel theorem here
uses a genuinely different q-th power of the distance AFTER selecting the
interval and keeps its explicit polynomial kernel hypothesis. No extension
to the Gaussian full-mark current is made.

HGC28 v1, d556e8392e794dd2b93f87667571e98fc1be79d0, supplies the distinct
conditional native ledger with an unpaid signed cross term. Its source and
receiving estimates apply to its declared linear loss; they have not been
silently imported for FNH1.

EQT28 v1, c684a95b39398b361f545001e32f50c3ea6afc6c, shows why actual raw
tail continuation and the mixed source must be checked together. Its
quadratic-tail loss is not FNH1 and is not used to assert q-th moments here.

The new established content, subject to audit, is FNH2--18 in the stated
fixed polynomial observation setting and the uniform full-mark mixture
estimate FNH23. The exact unresolved continuation is the auxiliary dilation
current in sections 7--8, with genuine native history and receiving work.
