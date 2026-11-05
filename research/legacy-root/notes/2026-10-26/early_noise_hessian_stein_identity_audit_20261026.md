# Fresh whole-source audit of the early-current Hessian identity

Date: 2026-10-26. Auditor: `/root/fresh_target_attack/parabolic_fiber/ehs_fresh_audit`.

**Frozen-source verdict: NO_GAP_FOUND in the stated finite-clock auxiliary
identity and short-time obstruction.** The Brownian integration by parts
has the stated signs and consumes the full favorable coefficient diffusion.
The binary prior gives a strictly positive early Hessian contribution after
the actual averages. The transported observable gives the same order-T
positive contribution with globally bounded source and outgoing energy of
order T^3. This excludes the specific T-uniform Gamma/source-only bound
EHS5.6. It does not exclude a bound retaining the entropy edges, prove a
sign for the complete interpolation current, or resolve the target.

This is a fresh reconstruction of the complete source, not an assembly of
earlier component reviews. I read the entire following files and did not
read the previous EHS reviews mentioned in the source's provenance:

- `early_noise_hessian_stein_identity_20261026.md` (EHS), verified by
  `git hash-object` as `17d44b3837bab6c7e1fdf54c8d66570a71cadd56`;
- `finite_clock_colored_entropy_balance_20261026.md` (FCE), verified as
  `87305722832578d82b6424218b79195bf85bb924`;
- the complete current `solution_color_clock_bridge_20261026.md` (SCB).

The workspace is a materialized directory without Git metadata; the
reported hashes are Git blob hashes computed directly from the complete
file bytes. FCE's exact interpolation formula, actual-clock conditioning,
and retained entropy edges are the relevant supplied inputs. I checked
their use below, without claiming a new audit of all upstream FCE lemmas.

## 1. Reconstruction of the Brownian identity

Fix the pre-prior, clock size q, amplitude, and copied covariance. At
0<s<q, use the source's notation A=H'_(q-s)(B_s), A'=H''_(q-s)(B_s),
and let m be the posterior color at O=Z_s+G. Conditioning on O gives

    2 integral p Cov(A^2/2,zeta | O) m_vv
       = E[A^2 (zeta-m) m_vv].

The factor m_vv is measurable in O, so this is exactly EHS1.1; there is
no missing factor two. While differentiating with respect to B_s, the
prestate, the independent observation Gaussian, and the posterior function
m(.) are held fixed. Consequently

    partial_B m(O)=A m_v(O),
    partial_B m_v(O)=A m_vv(O),
    partial_B[A(zeta-m)]
       = A'(zeta-m)+A b-A^2 m_v.

Gaussian integration by parts, with B_s of variance s, therefore yields

    H_s = E[(A B_s/s-A')(zeta-m)m_v]
          - E[A b m_v] + E[A^2 m_v^2].

This verifies every sign in EHS1.2. FCE4.3, after integrating out the
observation, has instantaneous current

    -E[(A^2-2a)m_v^2] + H_s + 2E[A b m_v].

Substitution cancels the entire -E[A^2 m_v^2] term and gives precisely

    2a E[m_v^2] + E[A b m_v]
       + E[(A B_s/s-A')(zeta-m)m_v].

In particular, keeping the original coefficient coercivity after this
substitution would count it twice. Posterior centering kills a factor
depending only on O; it does not kill the displayed latent Stein factor.

For each fixed s>0 and q-s>0, the analytic justification is also sound.
Heat smoothing gives bounded A and bounds of order (q-s)^(-1/2) for A'
and b. Gaussian posterior score estimates give integrable m_v, m_v^2,
and m_vv. Cauchy--Schwarz controls the B_s m_v factor. Localization in
B_s thus permits the integration by parts and its limit. No derivative
of the state dependence of the frozen tail map enters this calculation.
There is no assertion here that the individual B_s/s terms remain
uniform as s decreases to zero; the endpoint argument below uses the
original Hessian pairing, not this singular-looking representation.

## 2. Exact reconstruction of the binary sign

For T_z(b)=c(y)b, heat smoothing leaves T unchanged, A=c(y), and A'=0.
For F=g(y), a jump leaves its color unchanged. Thus zeta=F_pre,
b=J_q=Gamma_(K_A)(F)=0 exactly, regardless of the prior.

At the initial two-point prior, the s=0 observation has common covariance
Sigma=2a(C+q E_v). Write d=z_1-z_0, D=d^T Sigma^(-1)d>0,
k=log(pi/(1-pi))<0, and beta_v=(Sigma^(-1)d)_v. Bayes' formula gives

    W=k+d^T Sigma^(-1)(O-(z_0+z_1)/2),
    m=1/(1+exp(-W)),
    m_vv=beta_v^2 m(1-m)(1-2m),
    Cov(kappa,F_pre | O)=Delta kappa m(1-m).

Hence EHS2.2 follows. To verify its strict sign directly, the density of W
is proportional to

    exp[-(w-k)^2/(2D)]
       [(1-pi) exp(-(w-k)/2)+pi exp((w-k)/2)]
     = positive_constant * cosh(w/2) exp[-(w-k)^2/(2D)].

The remaining integrand is

    f(w)=-tanh(w/2)/(16 cosh^3(w/2)).

For w>0, f(w)<0 and f(-w)=-f(w)>0. Since k<0,

    exp[-(-w-k)^2/(2D)] > exp[-(w-k)^2/(2D)].

The paired contribution at w and -w is strictly positive for every w>0.
The integral is finite and strictly positive. Thus H_0>0 if beta_v is
nonzero, with no small-separation or small-variance approximation.

Since d=(y_1-y_0,0), in the scalar two-dimensional phase space

    beta_v = -(2a C_yv)(y_1-y_0)/det(Sigma).

For the actual copied covariance process in FCE2.1,

    C_yv(h) = - integral_0^h (h-u) dS_u < 0

almost surely at every fixed h>0. The strict inequality follows from
positive stable-clock increments in, for example, (0,h/2). The full
copied covariance is positive definite as stipulated by FCE. Therefore
beta_v is nonzero almost surely. Time reversal of the clock is not needed
for this sign, and no mistaken identification of joint h-indexed laws is
being made.

For clarity about admissibility, one can make the source's choice of c
fully explicit by setting c(y)=c_0+(c_1-c_0)g(y), with 0<c_0<c_1.
Then c_0<=c(y)<=c_1, which supplies the uniform lower and upper derivative
bounds the source states are imposed. Smooth positive bounded c alone
would not imply a uniform lower bound for an arbitrary c; the displayed
choice realizes the stated existential construction without changing it.

## 3. Uniform posterior-Hessian bound

The following direct score calculation supplies both EHS3.1 and the
domination needed later. It works for any hidden prior and any label
L in [0,1], including a label depending on the current Brownian mark.
Let the independent external Gaussian have covariance

    Sigma_ext=2a(C+rho E_v),
    tau=(Sigma_ext)_vv-(Sigma_ext)_vy^2/(Sigma_ext)_yy
        =2a(C_vv-C_vy^2/C_yy+rho).

Let S=partial_v log G_(Sigma_ext)(O-Z). As a random variable before
conditioning on O, S is centered Gaussian with variance tau^(-1), and
the normalized second Gaussian derivative is S^2-tau^(-1). Denote the
colored density by n to avoid collision with the clock-size notation q.
Then

    p_v/p=E[S | O],
    m_v=E[(L-m)S | O],
    m_vv=E[(L-m)(S^2-tau^(-1)) | O]
             -2 E[S | O] m_v.

In particular,

    integral p m_v^2 <= tau^(-1),
    integral p (p_v/p)^2 <= tau^(-1),
    integral p |m_vv|
       <= E|S^2-tau^(-1)|+2 tau^(-1)
       <= 4 tau^(-1).

This bound does not require a moment bound on the hidden prior or an
inverse-moment estimate for C. For q in [epsilon,Q] and s<=epsilon/2,
rho=q-s>=epsilon/2, so tau>=a_0 epsilon. As A is uniformly bounded,

    |H_s| <= L^2 integral p |m_vv|
           <= 4 L^2/(a_0 epsilon).

This proves the claimed uniform bound over copied covariances, actual
conditional priors, and bounded colors. The possible large size or
near-degeneracy of the copied stable covariance causes no problem on
this early portion of the current interval.

For the stationary binary example the observation components have
covariances 2a[C+(q-s)E_v]+c_i^2 s E_v, exactly as stated. Their smooth
Gaussian densities and derivatives give continuity of H_s at s=0 for
fixed positive C. Equivalently, this follows from the score calculation
and the explicit finite Gaussian mixture.

Choose theta with theta Q<=epsilon/2. For each fixed q,a,h and copied
covariance,

    (1/theta) integral_0^(theta q) H_s ds -> q H_0.

The preceding bound dominates this expression by a constant times q.
The h interval, logarithmic a interval, and current annulus all have
finite measure. Dominated convergence therefore gives the limit asserted
in EHS3. Its value is finite and strictly positive by the binary sign.
One sufficiently small, fixed theta gives a strictly positive averaged
early functional. This theta is chosen before, and independently of, T.

## 4. Actual physical-time prior and the stationary source

FCE conditions on the revealed actual clock history and averages its
Brownian marks. Let lambda_A=nu([epsilon,Q])<infinity. Before the first
arrival, the initial velocities remain zero and the positions stay at
y_0 and y_1. The no-arrival event is independent of the initial label,
since the clock intensity is state independent. Thus the conditional
pre-prior on that branch is exactly the original two-point P, not a
reweighted or retrospectively conditioned prior.

For the stationary color, the branch's early functional equals its
initial value. All other histories have total probability
1-exp(-lambda_A r)=O(r), and the uniform bound in Section 3 controls
their conditional early functional. Consequently the fully averaged
functional converges to its strictly positive initial value. Compensating
a fresh current event uses the same pre-prior and intensity; future
arrivals have not been revealed, so no Palm-conditioning defect occurs.

The stationary color is an actual auxiliary PDE color with
L_A F=0 and h=-v g'(y). This source is generally unbounded globally but
has the required expected integrability. Indeed, starting with V_0=0,
centered jumps and c<=c_* give

    E V_r^2 <= c_*^2 J_A r,
    E integral_0^T |V_r g'(Y_r)|dr
       <= (2/3)||g'||_infinity c_* sqrt(J_A) T^(3/2).

The stationary example therefore rules out payment by the outgoing
Gamma budget alone in the stated FCE setting. It makes no unsupported
global bounded-source assertion.

## 5. Transported color: source and energy estimates

Set F(r,y,v)=g(y-rv) on one fixed time-dependent family, and then restrict
that family to shorter horizons T. Its transport derivative is exactly
zero. At a frozen current state put z=y-rv and U=c(y)B_q. Since E U=0
and E U^2=c(y)^2 q, the global Taylor estimate yields

    |E[g(z-rU)-g(z)]|
       <= (1/2)||g''||_infinity r^2 c(y)^2 q.

The global Lipschitz estimate independently gives

    E|g(z-rU)-g(z)|^2
       <= ||g'||_infinity^2 r^2 c(y)^2 q.

Integrating over the same actual annulus gives exactly EHS5.2, including
the factor one half in the source bound. Since J_A is finite,

    E(T)<=C_E T^3,
    S(T)<=C_S T^3,
    ||h||_infinity on [0,T] x phase <= C_h T^2,

with constants fixed independently of T. These estimates are global in
y and v; large velocity does not spoil the cancellation because both
derivatives of g are globally bounded. The finite upper clock cutoff is
essential for this argument: the integral of q against the full stable
clock measure diverges at infinity. The source explicitly retains this
restriction and draws no full-clock conclusion.

## 6. Nonlinear posterior continuity for the transported color

This is the main extra issue introduced by EHS5. On the branch with no
previous arrival, the hidden current state law, kappa=c_i^2/2, and
external observation Gaussian are independent of physical age r. Only
the terminal label changes:

    L_r=g(y_i-r c_i B_q),
    zeta_(r,s)=E[L_r | i,B_s].

For fixed current parameters, bounded convergence gives
zeta_(r,s)->i as r decreases to zero. The current observation density p
is fixed on this branch. Gaussian convolution therefore gives convergence
of the colored density and its first two velocity derivatives; dividing
by the strictly positive p gives convergence of m_r, m_(r,v), and
m_(r,vv). The conditional coefficient/color covariance converges as well.

Pointwise convergence alone would not suffice for the Hessian integral.
Here an explicit envelope closes that issue. In the score notation of
Section 3, uniformly over r,

    |m_(r,vv)(o)| <= B(o),

    B(o)=E[|S^2-tau^(-1)| | O=o]
           +2 |E[S | O=o]| E[|S| | O=o].

The fixed observation law p satisfies

    integral p B <= 4 tau^(-1).

Also |2 Cov(kappa,zeta_(r,s) | O)|<=L^2. Thus
L^2 p B is one integrable envelope, independent of r, for the exact
Hessian-pairing integrand. This proves convergence of the integrated
H_s(r), not merely its boundedness. The uniform early estimate
tau>=a_0 epsilon then permits all current-s, current-q, amplitude, and
copied-h averages by dominated convergence.

On histories containing at least one earlier arrival the conditional
pre-prior changes, but Section 3 still bounds the entire early functional
uniformly. Their total averaged contribution is O(r). Hence

    Phi_r = exp(-lambda_A r) Phi_r^(no arrival) + O(r)
          -> Phi_0 > 0.

This argument handles the posterior's nonlinear dependence on its prior
correctly: it decomposes the expectation over actual clock histories
first, rather than linearizing a posterior functional in a mixture of
unconditioned state laws. There are fixed T_0>0 and c>0 for which
integral_0^T Phi_r dr>=cT for every 0<T<=T_0.

## 7. Comparison, SCB scope, and unpaid entropy edges

All constants and choices are fixed before shrinking T: the two phase
points, pi, g, c, the current annulus, the copied-h rectangle, the
amplitude interval, and theta. Therefore

    E(T)+S(T)+sqrt(T E(T)) <= C_1 T^3+C_2 T^2.

No finite multiplier independent of T can bound the positive order-T
early Hessian contribution by this expression for all sufficiently small
T. The same conclusion applies if the proposed left side is enlarged to
the integral of positive parts or absolute values. The contradiction
already follows from the signed averaged contribution proved positive
near r=0.

SCB is not needed to establish this comparison: EHS5 uses the true
martingale terminal color throughout the exact Hessian functional. For
the particular martingale-color replacement, SCB4's Jensen argument
restricts to the current annulus and gives a bound by Q^alpha times the
actual truncated outgoing Gamma. This does not require the stable lower
bound used by SCB3 for the different, instantaneous observable color.
More generally, SCB5 establishes a replacement in its specified quadratic
variance-loss seminorm. It must not be read as a bound for an arbitrary
coefficient/color covariance-Hessian error. The source's main identity
and obstruction do not make or require that inference. In particular,
the phrase about SCB paying small color changes in EHS5 is ancillary to
the direct order-T versus order-T^2 comparison proved here.

At physical age zero the color prior is already nonconstant. At any fixed
positive covariance its centered posterior entropy is positive: the two
Gaussian observation laws with different means are distinct, so their
posterior label is nonconstant. FCE7 retains both temporal entropy edges
and both copied-h edges. None has been paid or removed by EHS. Such terms
can accommodate the order-T contribution, as can cancellation with other
terms in the complete signed interpolation current. The Gamma/source-only
comparison is therefore the precise obstruction, and the source states
the necessary limitation correctly.

No substantive source repair is required. The explicit uniformly positive
choice of c above and the distinction between SCB's own replacement norm
and an arbitrary Hessian pairing are useful precision notes. I made no
changes to EHS, FCE, SCB, the checkpoint, README, or SUMMARY, and made no
commit.

## Final-version addendum

The final EHS source has verified Git blob hash
`d800e3110d585ae88b8b35e56026d51e38ba861a`. I checked the changes against
the fully audited source above: they consist exactly of the explicit
choice c(y)=c_0+(c_1-c_0)g(y), the precise SCB4-only terminal-martingale
replacement statement, and updated status/provenance. Reversing those
four text blocks reproduces the earlier verified blob hash
`17d44b3837bab6c7e1fdf54c8d66570a71cadd56`, so there are no other source
changes in this revision. The two clarifications are correct and do not
alter the argument. **Final-source verdict: NO_GAP_FOUND**, with the same
finite-clock scope and unpaid initial/other entropy edges described
above. This addendum is a verification of the revision, not a second
whole-file reconstruction. No source edits were made by the auditor.
