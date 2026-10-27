# Martingale cancellation improves the fast-reset observation scale

Date: 2026-10-27. Author: `/root`.
Status: complete auxiliary candidate; independently reconstructed in discussion
with `/root/final_actual_law`, with a frozen-file audit requested below.
This improves an actual-law coupling. It does not prove the missing uniform
spatial-label trace or the unrestricted Holder estimate.

Input: the actual/free coupling and free Gaussian overlap calculation in
`fast_reset_actual_random_flight_coupling_20261027a.md` (FRF), read completely.
The new argument below is for1<sigma<2. For0<sigma<=1, FRF's existing
fractional-moment argument already gives the final observation-scale claim.

## FMCa1. Exact cancellation on the coupled actual space

Use FRF's actual original jump component K_t(w)<=Lambda|w|^(-d-sigma),
increment evenness, zero symmetric-truncation drift, no continuous velocity
martingale, and genuine resets at deterministic rate q>=1. Couple the free
flight with the SAME initial phase point and SAME reset times and receiving
velocities. The receiving law need not be Gaussian for this difference
estimate; Gaussianity is used later for reference overlap.

Let M be the original velocity component, excluding every reset jump, and
write N for the reset count. For1<sigma<2 and1<p<sigma, M is a true Lp
martingale on each fixed finite horizon, with M_0=0 and

    E sup_(t<=T)|M_t|^p <= C_T.                              (FMCa1.1)

The stable upper-bound maximal tail estimate in FRF2 gives this bound by
integration. Large original jumps have a finite first moment because
sigma>1; their compensating drift vanishes by evenness. This assertion
about the raw martingale is NOT extended to sigma<=1.

Put Y=V-Vbar and Delta X=X-Xbar. At every reset both velocities become the
same receiving mark, so Y resets to zero. Between resets it changes by M.
Consequently, on the actual filtration,

    dY=dM-Y_- dN,       d(Delta X)=Y dt,       Y_0=Delta X_0=0.

With Ntilde=N-qt, exact cancellation gives

    Delta X_t+Y_t/q
         =M_t/q -(1/q) integral_0^t Y_(s-) dNtilde_s.          (FMCa1.2)

This is a predictable martingale identity. No future reset duration is
conditioned on and no original increment is made independent of the clock.
Pathwise, if S is the latest reset before t, then Y_t=M_t-M_S; before the
first reset use S=0. Thus

    sup_(t<=T)|Y_t| <= 2 sup_(t<=T)|M_t|.                    (FMCa1.3)

## FMCa2. A uniform instantaneous moment of the velocity difference

Set epsilon=q^(-1/sigma) and

    phi_q(y)=(epsilon^2+|y|^2)^(p/2).

For phi_1(y)=(1+|y|^2)^(p/2), its centered second difference is bounded
uniformly in y by C min(|w|^2,|w|^p). The small-mark bound uses its bounded
Hessian, and the large-mark bound uses the global (p-1)-Holder gradient
for1<p<2. Since p<sigma<2, integration and scaling imply

    sup_y |L_K phi_q(y)| <= C epsilon^(p-sigma)
                             =C q^(1-p/sigma).             (FMCa2.1)

The bound is uniform over the actual predictable coefficient, which may
depend on the entire joint history. The reset part of Y's generator is
exactly q[phi_q(0)-phi_q(Y)]. Dynkin's formula with the integrating factor
exp(qt) therefore gives

    E phi_q(Y_t) <= exp(-qt)phi_q(0)
        + integral_0^t exp(-q(t-s))
                   [q phi_q(0)+C q^(1-p/sigma)]ds
                      <=C q^(-p/sigma).                     (FMCa2.2)

In particular E|Y_t|^p<=C q^(-p/sigma). To justify the unbounded test,
localize first; phi_q is nonnegative, its large-jump integral is finite
because p<sigma, and its generator has the displayed global upper bound.
Apply the stopped integrating-factor inequality and Fatou as the localization
is removed. This preserves the explicit constants after division by exp(qt).
No unweighted second moment of the stable velocity is needed.

## FMCa3. Pay the compensated reset martingale

For1<p<2, the martingale maximal inequality followed by subadditivity of
the optional jump quadratic variation to the power p/2 gives

    E sup_(t<=T)|(1/q)int_0^t Y_(s-)dNtilde_s|^p
       <= C_p E sum_(s<=T, Delta N_s=1)|Y_(s-)/q|^p
       = C_p q^(1-p) int_0^T E|Y_s|^p ds
       <= C_T q^(1-p-p/sigma).                            (FMCa3.1)

This argument is valid even when the reset integrand has no second moment.
Localize the finite-rate compensated integral first and pass using the
finite p-moment bound. The last equality uses its actual compensator q ds;
independence from Y is not required.

Combining (FMCa1.1)--(FMCa1.3) with (FMCa3.1) proves

    E sup_(t<=T)|X_t-Xbar_t|^p
              <=C_T [q^(-p)+q^(1-p-p/sigma)]
              <=C_T q^(-a_p),
    a_p=p(1+1/sigma)-1>0.                                 (FMCa3.2)

Since p<sigma, a_p<p; hence the displayed second term indeed pays the
q^(-p) terms for q>=1. The difference estimate does not require an initial
velocity moment, since the two initial velocities agree.

## FMCa4. Actual positive overlap at every scale q^(-kappa), kappa<1

Let U be independent uniform time in a fixed positive interval[t_0,T],
and G an independent standard spatial Gaussian. Gaussian L1 translation
and the Lipschitz binary-risk integrand ab/(a+b), as in FRF4, give

    |E Var(I|U,X_U+rG)-E Var(I|U,Xbar_U+rG)|
       <= C r^(-1) E|X_U-Xbar_U|
       <= C_T r^(-1) q^(-a_p/p).                           (FMCa4.1)

The first-moment step here is intentional: for p>1 one cannot replace
min(1,z) by z^p for small z. Holder's inequality and (FMCa3.2) give the
valid estimate used above.

As p increases to sigma from below,

    a_p/p=1+1/sigma-1/p ->1.

Thus, for every fixed0<kappa<1, choose1<p<sigma with kappa<a_p/p. With
r_q=q^(-kappa), the actual/reference binary risks differ by a quantity
tending to zero. FRF5--6 supply a positive reference lower bound for
compact initial positions, nontrivial initial tag masses, and a fixed
finite initial velocity moment. Therefore the ACTUAL Gaussian-observed
tagged spatial occupations retain positive common mass at that shrinking
scale, for all sufficiently large q.

For0<sigma<=1, FRF's original estimate with0<beta<sigma gives a risk
comparison C r^(-beta)q^(-a_beta). The same ratio
a_beta/beta=1+1/sigma-1/beta tends to1 as beta increases to sigma.
It gives exactly the same conclusion for every kappa<1. No raw velocity
martingale at these orders is used in this part of the argument.

Hence the actual-X scale restriction kappa<1/2 in the initial high-reset
discussion is unnecessary at EVERY order0<sigma<2. The separate corrected
position Z=X+V/q still has its own q^(-1/2) observation comparison; this
note proves overlap for X directly and does not improve that other bound.

## FMCa5. Exact target limitation

The process retains all original stable jumps. The Gaussian resets are
genuine finite-rate events in each fixed-q law. Their increasing rate is
allowed by the equivalent-law construction; it is not a new uniformly
elliptic kernel in the original target class.

To contradict LSP's fixed measurable spatial label, one still needs its
Gaussian Bayes risk under the CHANGING reset laws to tend to zero at
q^(-kappa), now for some kappa<1. Zero risk at zero noise for each fixed q
does not imply this uniform trace. The fixed-law logarithmic trace and
nonuniform change-of-law bounds have not supplied it. This cancellation
sharpens the remaining criterion but does not settle it, prove unsmoothed
overlap, or resolve the unrestricted Holder problem.
