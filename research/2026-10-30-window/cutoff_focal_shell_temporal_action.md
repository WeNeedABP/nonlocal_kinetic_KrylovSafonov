# Exact temporal Fourier cost of a retargeted stable shell

Date: 2026-10-30. Author: `/root/fixed_cutoff`; root proposed the
endpoint-versus-occupation focal-cost question and independently checked
the Fourier-history argument below.

Status: complete auxiliary theorem; independent audit requested.

The endpoint mechanism is inherited from ETV,
`cutoff_scalar_weak_limit_endpoint_tv_obstruction.md`, and SAC,
`current_single_active_shell_endpoint_cascade.md`, frozen blob
`f228a7724c948302ead2ce44aa9e49ace93f9601`. SAC gives a common pure spatial
endpoint using one active shell at a time. The result here is an exact
NONLINEAR temporal estimate for a finite-action shell, including arbitrary
deterministic retargeting of its focal time. It is not a first-order
response estimate. It does not control the infinite total action of SAC
or an arbitrary Borel phase-dependent row.

## FAT1. Statement and actual-law scope

Fix d>=1, 0<sigma<2, a0>0, a unit vector e, n>0, delta>0, and an even
function rho supported in {1/2<|w|<1}, with 0<=rho<=1. Write

    nu(dw)=|w|^(-d-sigma)dw,
    R_rho=integral rho(w)nu(dw),
    integral [1-cos(eta.w)]nu(dw)=c_(d,sigma)|eta|^sigma.

Let the law be scalar a0-stable on a fixed initial interval [0,tau],
where tau>0. Its initial phase has ANY probability distribution. After
tau, consider the deterministic Borel row

    k(t,x,v,w)=a0+epsilon b(t) rho(w/delta)
        cos(n[e.x+(F(t)-t)e.v]+phi(t)),                    (FAT1.1)

where |b|<=1, b=0 before tau, b has finite time support, F and phi are
arbitrary finite-valued Borel functions, and epsilon is small enough that
a0-epsilon and a0+epsilon lie within the required positive stable bounds.
The focal schedule F need not be continuous or close to the observation
time. The schedule is fixed independently of the future sample path.

Let P be the literal kinetic law with this row, and let P0 be the scalar
a0 law with the same initial phase distribution. Define

    D_n(t)=E_P exp(i n e.X_t)-E_P0 exp(i n e.X_t),
    A=2 epsilon R_rho delta^(-sigma) integral_tau^infinity |b(s)|ds.
                                                               (FAT1.2)

For every 1<=p<infinity,

    ||D_n||_(L^p([tau,infinity)))
       <= C_(sigma,p) [a0 c_(d,sigma) tau]^(-1/(sigma p))
                       n^(-1/p) [exp(A)-1].               (FAT1.3)

For p=infinity the corresponding bound is exp(A)-1. All constants are
independent of n, delta, b, F, phi, and the initial phase distribution.
No phase moment or density is required of that distribution.

The assertion also holds conditionally on retained data at time zero,
provided the scalar buffer noise is fresh relative to those data and
the schedules and the bound A are fixed after conditioning. It does NOT
assert the same Fourier closure for a focal schedule chosen predictably
from the evolving path.

## FAT2. Literal construction and exact Fourier equation

Use the deterministic additive Levy density

    [a0-epsilon |b(t)| rho(w/delta)]nu(dw)dt

and independent proposals with density
2 epsilon |b(t)| rho(w/delta)nu(dw)dt. Accept a proposal with probability

    [1+sgn(b(t)) cos(n[e.X_(t-)+(F(t)-t)e.V_(t-)]+phi(t))]/2.

There are finitely many proposals almost surely, since their expected
total number is A. Chronological acceptance constructs an actual law.
Every row is even in w, so the compensated physical drift on each finite
annulus is zero. The construction has no continuous velocity martingale
part and retains literal transport dX=Vdt. It requires neither a Borel
martingale-problem uniqueness theorem nor an assumed transition density.

Put Z_t=X_t-t V_t. Its jumps are (-t w,w), and its deterministic
transport vanishes. For fixed frequencies define

    G_t(xi,eta)=E exp(i[xi.Z_t+eta.V_t]),
    Psi_delta(q)=integral [cos(q.w)-1]rho(w/delta)nu(dw).

Then |Psi_delta|<=2 R_rho delta^(-sigma). The actual compensated
martingale identity for the bounded plane wave gives

    d_t G_t(xi,eta)
      =-a0 c_(d,sigma)|eta-t xi|^sigma G_t(xi,eta)
       +(epsilon b(t)/2) Psi_delta(eta-t xi)
          [exp(i phi(t))G_t(xi+n e,eta+n F(t)e)
           +exp(-i phi(t))G_t(xi-n e,eta-n F(t)e)].          (FAT2.1)

This is an integral identity at each fixed frequency. All integrands
are jointly measurable; bounded Fourier tests and finite shell activity
justify the stochastic Fubini step. The scalar part is retained in full.

The two frequency-shift coefficients have sum of absolute values at
most

    alpha(t)=2 epsilon R_rho delta^(-sigma)|b(t)|.           (FAT2.2)

The scalar diagonal evolution between any two times is multiplication
by exp[-a0 c_(d,sigma) integral |eta-s xi|^sigma ds], of modulus at most
one. These observations give an absolutely convergent pointwise Dyson
expansion. No norm continuity in a global BUC space is used.

## FAT3. What the scalar buffer pays

Before tau, independence of the additive stable increments gives

    |G_tau(xi,eta)|
      <=exp[-a0 c_(d,sigma) integral_0^tau |eta-s xi|^sigma ds].

There is c_sigma>0 such that, for all vectors xi,eta,

    integral_0^tau |eta-s xi|^sigma ds
                          >=c_sigma tau |eta|^sigma.       (FAT3.1)

For eta nonzero, project onto eta/|eta| and rescale s=tau r. The required
constant is bounded below by

    inf_(z in R) integral_0^1 |1-r z|^sigma dr >0.

The infimum is positive by continuity, coercivity as |z| tends to
infinity, and the fact that an affine function with intercept one cannot
vanish on an interval. This proof works for every sigma>0 and does not
use convexity of the sigma power.

Consequently, with c=a0 c_(d,sigma)c_sigma tau,

    |G_tau(xi,eta)|<=exp(-c|eta|^sigma), uniformly in xi.    (FAT3.2)

This unconditional buffer estimate is the precise source of the focal
alignment cost. Conditioning on the full history at tau would erase it.

## FAT4. Every nonlinear Fourier history has the same temporal width

Iterate the variation-of-constants form of (FAT2.1). Its order-k term
has ordered times

    tau<s_1<...<s_k<t

and signs eps_i in {-1,1}. At the final observation of exp(i n e.X_t),
the frequency is (xi,eta)=(n e,n t e). Following the k shifts back to the
scalar buffer gives the initial frequency

    xi_initial=n[1+sum_i eps_i]e,
    eta_initial=n[t+sum_i eps_i F(s_i)]e.                  (FAT4.1)

All intervening scalar factors have modulus at most one. The absolute
coefficient of a particular sign history is bounded by
product_i alpha(s_i)/2. Formula (FAT3.2) therefore bounds its terminal
time dependence by

    product_i [alpha(s_i)/2]
       exp(-c n^sigma |t+sum_i eps_i F(s_i)|^sigma).        (FAT4.2)

To justify the full iteration directly, the remainder after k iterations
has absolute value at most A^(k+1)/(k+1)!, because the unexpanded actual
characteristic function has modulus at most one. Hence it tends to zero
uniformly in the final frequency and time. The resulting scalar
multiple-integral series is absolutely convergent.

For a fixed history, extend the time indicator t>s_k to the whole real
line. Its stable bump has L^p norm

    C_(sigma,p) c^(-1/(sigma p)) n^(-1/p),                (FAT4.3)

independently of its center. Minkowski's inequality, followed by Tonelli
for the nonnegative bounds, applies to each order and to the series.
The sum over the 2^k signs cancels the factors 2^(-k), and

    integral_(tau<s_1<...<s_k<infinity)
                  product_i alpha(s_i) ds_1...ds_k=A^k/k!.

The order-zero term is exactly the scalar-law characteristic function.
Summing orders k>=1 proves (FAT1.3). All nonlinear feedback within this
actual one-shell law is included in the summation.

## FAT5. Pointwise focal envelope when the focus is fixed

When F(t)=T_* is constant, use instead Y_t=X_t+(T_*-t)V_t. The row shifts
only its Y Fourier variable; its V Fourier variable eta is unchanged by
every history. The scalar buffer then supplies

    integral_0^tau |eta+(T_*-s)xi|^sigma ds
       >= c_sigma tau [tau/(tau+|T_*|)]^sigma |eta|^sigma.
                                                               (FAT5.1)

Indeed the integral controls both the intercept eta+T_*xi and tau xi
by equivalence of norms on affine functions, and eta is their indicated
linear combination. Thus, writing c_* for the structural positive
coefficient in (FAT5.1) times a0 c_(d,sigma),

    |D_n(t)|<=[exp(A)-1]
                    exp[-c_* |n(t-T_*)|^sigma].           (FAT5.2)

This envelope is not needed for the retargeted theorem. Retargeting
changes the centers of individual nonlinear histories, but not their
integrated temporal width.

## FAT6. Kinetic scaling and the exact finite-action obstruction

Set p_kin=1+sigma and

    n=delta^(-p_kin),   H=delta^sigma,
    integral |b(t)|dt<=C_0 H.

Then A<=2 C_0 R_rho epsilon. For epsilon bounded above by a fixed
structural constant, (FAT1.3) gives

    integral_tau^infinity |D_n(t)|^2dt
                                 <=C_tau epsilon^2 delta^(1+sigma),
    integral_tau^infinity |D_n(t)|dt
                                 <=C_tau epsilon delta^(1+sigma).
                                                               (FAT6.1)

In particular, for any time interval I of length H,

    (1/H) integral_I |D_n(t)|^2dt<=C_tau epsilon^2 delta.   (FAT6.2)

For any fixed b_*>0 the set where the response has magnitude at least
b_* epsilon has time measure at most C_tau b_*^(-2) delta H. This
remains true if the shell is split into arbitrarily many sequential
packets with arbitrarily chosen deterministic focal targets: only its
total action occurs in the bound. There is no packet-count loss.

The unperturbed characteristic function itself satisfies, for t>=tau,

    |E_P0 exp(i n e.X_t)|
       <=exp[-a0 c_(d,sigma)n^sigma tau^(1+sigma)/(1+sigma)].

Thus the same normalized L^2 conclusion for the actual coefficient has
only this exponentially small baseline term added.

This is a rigorous temporal cost for a finite-action shell after a fixed
scalar buffer. It does not turn SAC's pure endpoint into a spatial
occupation tag, nor exclude occupation tags for general rows. In SAC,
each burst has order-epsilon action but there are infinitely many bursts,
so the total absolute Dyson action diverges. An attempt to apply
(FAT1.3) to that complete cascade would insert an infinite constant.

The argument also permits a finite family of focal modes and shells,
with A replaced by their summed absolute actions: in (FAT4.1), replace
the increments n F(s_i) by the chosen mode's frequency times its focus;
the final observation still contributes n t. This does not remove the
divergent-action obstruction for an infinite endpoint cascade.

## FAT7. Why a short conditional restart does not give width 1/n

A fixed positive buffer is essential for a scale-uniform bound. Start
the SAC one-burst law from phase zero at time T_*-K H, with its usual
scalar window before the active burst. The inherited exact ETV/SAC
calculation gives a scalar-versus-perturbed cosine difference of size
at least c epsilon at T_*, uniformly in delta. The kinetic change of
variables

    t=T_*-K H+H u,   v=delta v_tilde,
    x=delta^(1+sigma) x_tilde

makes the entire one-burst law, scalar comparison, and terminal Fourier
observable independent of delta. Continue both laws with scalar noise
after T_*. Their characteristic-function difference is continuous in
the rescaled observation time, by stochastic continuity and boundedness.
Hence, for some eta_*>0 depending on the fixed burst parameters and
epsilon, the difference remains at least c epsilon/2 on an interval of
physical length eta_* H after T_*.

Its temporal L^2 energy is therefore at least c_* epsilon^2 H, rather
than O(epsilon^2/n) with a constant independent of delta. This is fully
consistent with (FAT1.3): here tau is proportional to H, and its squared
constant includes tau^(-1/sigma), so

    n^(-1) tau^(-1/sigma) is proportional to H.

Consequently a conditional one-burst endpoint bias cannot itself be
assigned the narrower width 1/n. The narrower width is paid by an
earlier scalar velocity-spreading buffer that is retained in the
unconditional Fourier estimate. Preserving an analogue of that payment
through arbitrary earlier phase-dependent shells remains unresolved.
