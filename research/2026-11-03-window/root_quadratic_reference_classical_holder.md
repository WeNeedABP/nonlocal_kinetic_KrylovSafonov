# A classical Holder theorem under a uniform quadratic additive-reference budget

Date: 3 November 2026. Author: /root.
Status: complete proper-class theorem; independent audit requested.

This proves the repository's local Euclidean Holder conclusion with an
ADDITIONAL coefficient hypothesis: uniform finite L2 distance in the Levy
mark measure from one time-dependent additive reference. The perturbation
need not have finite L1 distance and need not be small in amplitude. The
Holder constant depends on the added quadratic budget. The unrestricted
target does not supply this budget, so this is not its resolution.

The proof uses an exact full-row change of measure. No small-jump cutoff
limit, rough-kernel well-posedness theorem, or derivative norm of the
individual solution enters the final estimate.

## QHT1. Statement and the exact extra hypothesis

Write sigma=2s in (0,2) and nu(dw)=|w|^(-d-sigma)dw. Use the exact
target domains D, Q, bounded classical solution f and source h. Write

    K(t,x,v,v+w)=k(t,x,v,w)|w|^(-d-sigma),
    lambda <= k <= Lambda,       k(t,x,v,w)=k(t,x,v,-w).

Suppose there is ONE measurable additive reference a(t,w), independent
of x and v, with

    lambda <= a(t,w) <= Lambda,       a(t,w)=a(t,-w),

and a finite constant B such that, for almost every base in Q,

    integral |k(t,x,v,w)-a(t,w)|^2 nu(dw) <= B.       (QHT1)

The reference may be arbitrarily irregular in time, radius and direction.
The original coefficient may be arbitrarily measurable in the phase
variables. There is no smallness assumption on B or Lambda/lambda.

Then, with

    alpha = sigma/(3 sigma+2) in (0,1/4),            (QHT2)

one has

    ||f||_(C^alpha((1/2,1)xB_(1/2)xB_(1/2)))
       <= C(d,sigma,lambda,Lambda)(1+sqrt(B))
                  [||f||_(L^infinity(D))+||h||_(L^infinity(Q))].
                                                        (QHT3)

The norms on the right are essential norms. The classical test
convention is the same as inherited SH1/TR1: local C1 regularity in
time and position and C2 in velocity on compact interior sets, with
bounded exterior velocity values. More generally the proof applies
whenever the localized classical stopped jump formula is valid; no
additional uniform derivative bound is requested. This statement
does not purport to redefine an ambiguous weaker solution notion.

The numerical exponent is not claimed optimal. Keeping the two phase
directions separate proves the stronger equal-time estimate

 |f(t,x,v)-f(t,x',v')|
    <= C(1+sqrt(B))(M+H)
       [|x-x'|^beta_x+|v-v'|^beta_v],                (QHT4)

    beta_x=sigma/(3 sigma+2),
    beta_v=sigma/(sigma+2),
    M=ess sup_D |f|,       H=ess sup_Q |h|,

on the slightly larger phase interior used below. This anisotropic
estimate is material for the time exponent; replacing both powers
prematurely by beta_x would lose a factor when sigma>1.

## QHT2. Borel representatives and global comparison rows

Take Borel representatives, symmetrize in w and clip to the stated
positive bounds, as in TR1. Fubini preserves the equation almost
everywhere on each compact classical comparison region. The function

    b(t,x,v)=integral |k(t,x,v,w)-a(t,w)|^2 nu(dw)

is Borel by Tonelli. On its exceptional null set {b>B}, replace k by a.
This preserves the a.e. equation and makes QHT1 hold at EVERY base.
Extend k by a outside Q and extend a measurably in time within the same
bounds. All extensions remain even. Thus the whole-space row used in
the comparison satisfies QHT1 pointwise and agrees with the original
one almost everywhere where the equation is used.

This representative repair does not assume that an arbitrary rough
law avoids a null set. The exact comparison law constructed next is
equivalent to an additive path law; its occupation absolute continuity
will explicitly pay this point.

## QHT3. Exact full-row realization, path entropy and occupation density

Fix a deterministic physical starting time t, phase z=(x,v), and a
backward elapsed horizon h>0 within the retained time interval. Under
R, construct the additive velocity process with deterministic even
coefficient a(t-r,w), 0<=r<=h, zero canonical truncation drift, and no
continuous martingale part. Put

    X_r=x-integral_0^r V_q dq,       V_0=v.

This is a backward comparison process, not a time reversal of a
previously selected physical process. Define predictably on its
canonical history

    k_r(w)=k(t-r,X_r,V_(r-),w),
    theta_r(w)=k_r(w)/a(t-r,w).

The ratio theta belongs to a fixed compact subinterval of (0,infinity),
and QHT1 gives the deterministic quadratic-clock bound

 integral_0^h integral (theta-1)^2 a nu dr <= B h/lambda. (QHT5)

Let N be the reference velocity jump measure. Define

    Z_r = stochastic exponential of
          integral_0^r integral (theta-1)(N-a nu dq).

Here and below infinite small-jump integrals are the compensated L2
limits. For any fixed p>1, the usual exponential-power identity gives

 Z_r^p = Ecal(integral(theta^p-1)(N-a nu dq))_r
         exp(integral_0^r integral
               [theta^p-1-p(theta-1)] a nu dq).

On theta's compact positive range the bracketed expression is bounded
by C_p(theta-1)^2. Stop first; the positive exponential factor is a
supermartingale. The stopped p-moments are at most exp(C_p B h).
Uniform integrability then proves E_R Z_h=1. This is precisely the
elementary deterministic-clock argument used in QAC/QGS, with its
change-of-measure direction reversed.

Also log Z_h is finite almost surely: its martingale part is
integral log(theta)(N-a nu dr), with finite L2 clock, and its drift
integral a[log(theta)-theta+1] nu dr is absolutely finite. Hence
0<Z_h<infinity R-almost surely. Set dP=Z_h dR. The two path laws are
equivalent on the finite horizon.

Under P the jump compensator is exactly k_r(w)nu(dw)dr. The canonical
small-mark drift correction is absolutely finite, because

 integral_(|w|<=1) |w| |k_r-a| nu(dw)
   <= [integral_(|w|<=1)|w|^2 nu(dw)]^(1/2) sqrt(B).

Its vector integral is zero by evenness. The continuous velocity
martingale part remains zero, and the pathwise relation X'=-V is
unchanged. Thus P is an ACTUAL realization of the full original
comparison row. Existence is obtained directly; no uniqueness or
Markov selection theorem for arbitrary Borel rows is invoked.

Writing log Z under its P-compensator and using QHT5 with the
comparable coefficients gives

 KL(P||R)
   = E_P integral_0^h integral
       [k_r log(k_r/a)-k_r+a] nu(dw)dr
   <= C B h.                                           (QHT6)

The compensated log integral has mean zero because its predictable
L2 clock is deterministically bounded. The convex bracket is bounded
by C|k_r-a|^2 on the fixed coefficient interval. Consequently, for
EVERY bounded path observable F,

    |E_P F-E_R F| <= C ||F||_infinity sqrt(B h).          (QHT7)

This is the total-variation consequence of the elementary relative
entropy inequality (Pinsker); constants absorb either convention for
the total-variation norm. In particular it applies to the genuine
terminal phase observable without continuity assumptions on F.

The additive full-phase endpoint under R has a density at every
strictly positive elapsed time. Indeed its characteristic exponent
has real part bounded above by

    -c lambda integral_0^r |eta-q xi|^sigma dq,

which, after kinetic scaling, is at most -c|(xi,eta)|^sigma.
Fourier inversion applies. Path absolute continuity P<<R therefore
gives full-phase endpoint and spacetime occupation absolute continuity
for P. Its own-stopped occupation is dominated by that full occupation.
This pays all a.e. coefficient, source and essential-norm repairs from
every deterministic initial phase, including exceptional initial bases.

## QHT4. Uniform L1 gradients for the additive endpoint density

For completeness, the needed AR2/TR2 analytic estimate has no
regularity requirement on a. Normalize an interval of length h by
velocity h^(1/sigma) and position h^(1+1/sigma). Its coefficient is
some deterministic even a_h(q,w) between lambda and Lambda, and its
normalized exponent is

    Psi(xi,eta)=integral_0^1 integral
       [1-cos((eta-q xi).w)] a_h(q,w) nu(dw)dq.

Stable ellipticity and the finite-dimensional norm inequality give

    Psi(xi,eta) >= c |(xi,eta)|^sigma.

Split the driving marks at |w|=1 in these normalized variables.
The large-mark exponent is bounded uniformly. The small-mark
characteristic function consequently decays as C exp(-c|frequency|^sigma).
Every frequency derivative of order at least two of its exponent is
bounded by a finite bounded-mark moment. Its first derivative has a
polynomial bound by sine cancellation and the finite second moment.
Differentiation of the characteristic function shows that it and
all of its derivatives decay faster than any fixed polynomial.
Fourier inversion and integration by parts therefore give a Schwartz
small-mark density with a UNIFORM L1 norm for each first derivative.

The independent large-mark endpoint law is a probability measure.
Convolution with it preserves these L1 derivative bounds. Thus the
normalized full endpoint density p satisfies

    ||grad_x p||_1 + ||grad_v p||_1 <= C.               (QHT8)

Only this unweighted bound is needed; no large-mark first moment is
assumed. Rescaling and translating from (x,v), whose deterministic
backward endpoint is (x-hv,v), give for any bounded Borel payoff g

 |R_(t,h)g(x,v)-R_(t,h)g(x',v')|
  <= C ||g||_infinity min(1,
       |x-x'| h^(-1-1/sigma)+|v-v'| h^(-1/sigma)).     (QHT9)

The velocity term includes the induced position shift h(v-v').
The estimate is uniform in absolute time, duration and all measurable
reference profiles satisfying the coefficient bounds.

## QHT5. True exits and a.e. classical comparison

Choose smooth spatial and velocity cutoffs equal to one on B_(7/8)
and supported in B_(15/16), and let G be their product with f,
extended by zero in the phase variables. All values used in G are
interior classical values, so |G|<=M everywhere. Exterior velocity
values of f may first be clipped to [-M,M]; Fubini preserves the
equation almost everywhere, exactly as in TR4.

On comparison bases x,v in B_(3/4), the free kinetic derivative of
G is that of f. The collision cutoff difference is supported on
|w|>=1/8 and is bounded by C Lambda M. Therefore

    |(partial_t+v.grad_x)G-L_k G| <= H+C M =:H_0       (QHT10)

almost everywhere there. No derivative of f occurs in H_0.
All derivatives used to justify its classical stopped jump formula
are bounded on each fixed compact comparison time interval; their
sizes do not enter the ensuing inequality.

Start at t in (1/2,1), x,v in B_(5/8), take 0<h<=h_0 for a fixed
small structural h_0 (for example 1/64), and stop P at its first
exit from B_(3/4)xB_(3/4), capped by h. Call this elapsed stop zeta.
Until a velocity exit, its bounded speed prevents a spatial exit
over this interval. The stable upper-row maximal estimate gives

    P(zeta<h) <= C h.                                (QHT11)

To see the estimate directly, a jump larger than a fixed fraction
of the interior velocity margin has probability at most C h. The
remaining compensated small-jump martingale has quadratic variation
at most C h times that margin to power 2-sigma; Doob's inequality
pays the same probability. Evenness removes the truncation drift.

The exact P occupation density pays QHT10's exceptional set. The
backward classical stopped jump formula, with TRUE exit velocity
and time, consequently yields

    |f(t,z)-E_P G(t-zeta,Z_zeta)| <= H_0 h.

Replacing the stopped payoff by G(t-h,Z_h) costs at most 2M P(zeta<h).
This retains and bounds the whole exit face; it does not substitute
a fictitious continued solution on an exit path. Finally QHT7,
applied to the terminal payoff of the exact full path, proves

 |f(t,z)-R_(t,h)[G(t-h,.)](z)|
    <= C(M+H)h+C M sqrt(B h).                        (QHT12)

This is the key approximation. It is pointwise at every retained
initial phase, uniform in the solution and comparison parameters,
and contains no cutoff limit or unbounded classical derivative norm.

## QHT6. Equal-time phase estimates

For two retained states at the SAME physical time, use QHT12 with
the same h and the same bounded terminal payoff G(t-h,.), then QHT9.
For a change r=|v-v'| in velocity alone,

 |f(t,x,v)-f(t,x,v')|
   <= C(M+H)[r h^(-1/sigma)+(1+sqrt(B))sqrt(h)]

when h<=h_0; the h term was bounded by sqrt(h). For sufficiently
small r take h=r^(2 sigma/(sigma+2)). The two powers balance at
r^beta_v. For larger r, the trivial bound 2M supplies the same
estimate with a structural constant depending on h_0.

For a change r=|x-x'| in position alone, the corresponding estimate
has r h^(-1-1/sigma). Choose h=r^(2 sigma/(3 sigma+2)) when it is
below h_0. This gives the exponent beta_x. Joining the two changes
through the intermediate phase (x',v) proves QHT4 on B_(5/8)xB_(5/8).
All constants are bounded by C(1+sqrt(B))(M+H). Convexity of each
phase ball keeps the elementary coordinate comparisons inside the
retained set; no temporal regularity of a was used.

## QHT7. Time comparison without losing the position exponent

Let t'=t-h with t,t' in (1/2,1), and start z in B_(1/2)xB_(1/2).
Use QHT12 and then compare the additive payoff at time t' to f(t',z).
Except on an event of probability at most C h, the reference endpoint
lies in B_(5/8)xB_(5/8). This follows from the same upper-row maximal
estimate and the fixed initial margins. On that event G=f and QHT4
applies. The complementary payoff costs at most 2M C h.

For every p<sigma, the additive upper-row maximal estimate gives
E_R sup_(r<=h)|V_r-v|^p <= C_p h^(p/sigma). Since both beta_x
and beta_v are strictly below min(1,sigma), it follows that

    E_R |V_h-v|^beta_v <= C h^(beta_v/sigma),
    E_R |X_h-x|^beta_x
       <= C[h^beta_x+h^((1+1/sigma)beta_x)].         (QHT13)

The first position term is the actual ballistic displacement of the
bounded initial velocity. It must not be dropped. Hence

 |f(t,z)-f(t',z)|
  <= C(1+sqrt(B))(M+H)
      [sqrt(h)+h+h^(beta_v/sigma)+h^beta_x
                                      +h^((1+1/sigma)beta_x)].

For 0<sigma<2,

    beta_x < 1/(sigma+2)=beta_v/sigma,
    beta_x < 1/2,

where the first strict inequality is equivalent to
(sigma-2)(sigma+1)<0. Thus every term is at most a constant times
h^beta_x for h<=1. Larger time differences are paid by 2M.
Combining this with QHT4 proves the Euclidean estimate QHT3 with
alpha=beta_x. The estimate is uniform up to the open target time
endpoint; no regularity at a fictitious time beyond 1 is used.

## QHT8. A genuine extension beyond finite total-rate perturbations

For example, if for some gamma>sigma/2,

    |k(t,x,v,w)-a(t,w)| <= C_0 |w|^gamma,
                      0<|w|<=1,

then QHT1 holds with

    B <= |S^(d-1)| C_0^2/(2 gamma-sigma)
               +C(d,sigma)(Lambda-lambda)^2.

The second term pays all marks larger than one. For gamma in
(sigma/2,sigma], a nonzero perturbation of this size can have
INFINITE integral |k-a| nu at every active base. Arbitrary bounded
measurable state dependence of its amplitude is permitted, provided
the displayed coefficient interval is respected. Thus QHT applies
beyond the inherited finite-L1 perturbation mechanism. At gamma=sigma/2,
a logarithmic improvement |w|^(sigma/2)/log(e/|w|)^p with p>1/2
also gives a finite quadratic budget.

No claim is made when B is infinite or nonuniform. PPL's annular
profile-preserving perturbations show why a preassigned B bound
cannot be extracted merely from the sharp-profile fidelity data.
Choosing a useful reference or proving a profile-sensitive alternative
for EVERY original row remains part of the unrestricted problem.

## Exact dependencies and scope

- QAC, `root_quadratic_row_action_absolute_continuity.md`,
  `2a98c340aaf79e3daba612cc45794f5bede2e937`: deterministic quadratic
  exponential clocks, positive likelihoods, drift cancellation and entropy.
- AR, `../../additive_reference_holder.md`,
  `110105d0ffbbf3fdd4413367b80cbfa56182cef0`, read completely:
  uniform additive Fourier/gradient estimate and essential-norm cutoff.
- TR, `../../time_dependent_reference_holder.md`,
  `637abb483ddb16c1a524b6b7055de737e41ed35e`, read completely:
  measurable-time coefficient conventions and the exact a.e. classical
  localization interface. QHT replaces its finite-proposal AC argument
  by exact full-row path equivalence and does not use its smallness premise.
- PPL, `pairing_profile_preserving_annular_law_perturbation.md`,
  `7e1c7df81bb0807c1ad1f91a2673e1e85e7d12b7`: only for the final
  limitation concerning a preassigned action estimate.

The theorem is a new proper-class result with its explicit B-dependent
constant. It is not a complete candidate for Target v1.
