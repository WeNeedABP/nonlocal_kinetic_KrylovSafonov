# Full diagonal live-posterior crossvariation vanishes on the original law

Date: 2026-10-29. Author: /root/binary_current.
Status: proved auxiliary estimate; independent audit requested.
The macroscopic coefficient-revelation current remains nonzero in the
sharp-failure reduction. This note pays its live-field cross term, not
that coefficient current and not the unrestricted Holder target.

Frozen sources read for this calculation:

- MRP, ../../sharp_profile_relaxed_martingale_realization_20261027a.md,
  24bf43568433987c8b6f000bae1ca60d227d8b25, including MRP7's BV source.
- ISS, ../../stable_copy_interval_score_source_check_20261027a.md,
  b9622a2d549f9a27696336b54724d206522d3da1, read in full. The additive
  primary heat-kernel input is used only at its saved ISS1 scope.
- SFC, ../../standard_unrevealed_future_copy_balance_20261027a.md,
  e408d5a447d86aa2e26fb8b807dcd2c12fbe1967, read in full.
- NCA, ../../actual_near_constant_absolute_copy_budget_20261027a.md,
  9ad3e8ca6406686e03367ddf2c7b5ca5667bca45, read in full, especially
  the exact full-original-kernel cross term in NCA4.
- NBM, ../../near_binary_uniform_microscopic_copy_budget_20261027a.md,
  fb6d9edbeccc4dc30efbe578a274903e74ef5add, reread in full for scope.
- SAP, binary_signed_transform_response.md,
  cf9cc2863eadc05919a00c5d3bc6c1eb14897f81.

## DJC1. Setup and the full-diagonal conclusion

Use the original actual sharp martingale M_t=U_alpha(t,Z_t), initial
bit I, and fixed horizon [0,T]. Put F=clip_[0,1]U_alpha. Its ORIGINAL
law has

    sup_t E|F(t,Z_t)-I|<=C alpha,
    E dist(M_T,[0,1])^2<=C alpha^2,
    |F(t,z)-F(t,z')|<=K d_k(z,z')^alpha,

with K uniformly bounded, 0<alpha<=alpha_0<min(1,sigma/2), and the
full MRP square-integrable martingale and continuous BV-source inputs.
The actual multiplier k_t(w) is predictable, even, and in the original
interval [lambda,Lambda]. All dimensions d>=1 are allowed.

Let q_h be SFC's standard UNREVEALED independent stable-copy density.
For the actual time-t prior define

    p_h=q_h*Law(Z_t),
    m_h(o)=E[F(t,Z_t)|Z_t+G_h=o],
    R(t,h)=E|F(t,Z_t)-m_h(Z_t+G_h)|^2.

This is the posterior of the LIVE clipped field, not of I. The actual
cross term in SFC/NCA is

    C_K(t,h)=E int k_t(w) Delta_w F(t,Z_(t-))
          int q_h(g)[m_h(Z_(t-)+(0,w)+g)-m_h(Z_(t-)+g)]dg nu(dw).

Then the stronger absolute bound holds on the ENTIRE terminal diagonal:

    E int_0^T int k_t(w)|Delta_w F(t,Z_(t-))|
         int q_(T-t)(g)|Delta_w m_(T-t)(Z_(t-)+g)|dg nu(dw)dt
                       <=C alpha^(1/4).                (DJC1.1)

In particular int_0^T |C_K(t,T-t)|dt<=C alpha^(1/4). All marks,
all positive remaining copy horizons, and sigma>=1 are included.

## DJC2. A readout-energy bound from posterior risk

Fix one prior and one bounded field F in [0,1]. Put rho=h^(1/sigma),
R=E|F-m_h(O_h)|^2, and M_*=2(d+sigma). ISS/SFC give

    |grad_v log q_h|<=C/rho,
    q_h(z+(0,w))<=C(1+|w|/rho)^(M_*) q_h(z),           (DJC2.1)

and the second-derivative score bound. These hold also for p_h by
convolution. The slope shear in ISS3 produces exactly the velocity
scale rho; no spatial derivative factor is omitted.

The posterior derivative identity gives

    grad_v m_h(o)
      =E[(F-m_h(o)) grad_v log q_h(o-Z)|O_h=o].

Conditional Cauchy--Schwarz and integration imply

    int p_h|grad_v m_h|^2<=C rho^(-2) R,
    |grad_v m_h|<=C/rho.                              (DJC2.2)

For |w|<=rho, the fundamental theorem of calculus, Jensen, and the
bounded local translation ratio of p_h imply

    int p_h(o)|m_h(o+(0,w))-m_h(o)|^2do
                         <=C R |w|^2/rho^2.           (DJC2.3)

For larger shifts, compare both readouts to the SAME latent F. In the
shifted risk change o to o+(0,w), then apply DJC2.1 to q_h itself.
This gives

    E|m_h(O_h+(0,w))-F|^2
                    <=C(1+|w|/rho)^(M_*) R,

and therefore

    int p_h|Delta_w m_h|^2
       <=min(1,C R(1+|w|/rho)^(M_*)).                (DJC2.4)

Integrating DJC2.3 on |w|<=rho and DJC2.4 outside, splitting the
outer radial integral at R^(-1/M_*), proves

    int p_h(o) int |Delta_w m_h(o)|^2 nu(dw)do
             <=(C/h) R^kappa,
    kappa=sigma/M_* in (0,1).                        (DJC2.5)

The zero-risk case is immediate; constants absorb the bounded range
where C R>=1. The coarse pointwise bound also holds:

    sup_o int |Delta_w m_h(o)|^2nu(dw)<=C/h.           (DJC2.6)

For DJC2.6 use the uniform gradient in DJC2.2 at small shifts and
|Delta m_h|<=1 at large shifts. No prior density or lower atom mass
was used anywhere in these estimates.

## DJC3. Global Holder control pays a random bracket's second moment

The comparison estimator F(t,O_h), the exact global modulus, and the
stable copy's 2alpha moment give, uniformly in physical time,

    R(t,h)<=C h^(2alpha/sigma),         0<h<=T.         (DJC3.1)

The constants are uniform for alpha<=alpha_0<sigma/2. For h larger
than one, boundedness of F can be used as well; the fixed T only changes
the harmless constant. No near-constant assumption on the mixed prior
is needed for this estimator.

Set h(t)=T-t. Define the predictable actual-state readout energy

    B_t=int k_t(w) int q_(h(t))(g)
            |Delta_w m_(h(t))(Z_(t-)+g)|^2 dg nu(dw).

By DJC2.6 and k<=Lambda, pointwise B_t<=C/(T-t). Its expectation is
bounded using DJC2.5 and DJC3.1:

    E B_t<=C (T-t)^(-1+2alpha kappa/sigma).

Thus

    ||B_t||_2<=C (T-t)^(-1+alpha kappa/sigma),
    ||int_0^T B_t dt||_2<=C_T/alpha.                  (DJC3.2)

The last step is Minkowski followed by the elementary power integral.
In particular this random bracket is finite almost surely and has a
controlled second moment, although its deterministic bound C/(T-t)
is not integrable to T. This is the step missing from a deterministic
first-difference terminal-tail estimate at high sigma.

## DJC4. Mark each actual jump with one fresh independent copy sample

Enlarge the actual jump measure by an independent mark g with law
q_(T-t)(g)dg at a physical jump time t. Its compensator is exactly

    k_t(w)nu(dw)dt q_(T-t)(g)dg.

This standard independent marking retains the entire original tagged
phase law and its martingale M. It does not assume an independent
copy process indexed by uncountably many physical times, and it does
not reveal a Gaussian covariance or stable subordinator to the posterior.
Only the marginal copy sample used in the exact cross term is added.

On this marked measure define the compensated martingale N with integrand

    G_t(w,g)=sign(Delta_w U_alpha(t,Z_(t-)))
                         |Delta_w m_(T-t)(Z_(t-)+g)|.

Then |Delta N|<=1 and its predictable bracket is
A_T=int_0^T B_tdt. DJC3.2 gives E A_T^2<=C/alpha^2 and E A_T<=C/alpha.
The original M may have a continuous part; N has none.

Here is a direct fourth-moment proof sufficient for this application.
Localize N and A first. Ito's jump formula and |G|<=1 give

    E N_T^4
      =E int [6N_-^2G^2+4N_-G^3+G^4] d(compensator)
      <=C E[(sup_t|N_t|^2) A_T]+C E A_T.

Use Cauchy--Schwarz and Doob's L4 maximal inequality. If X=E N_T^4,
the result is X<=C sqrt(X) sqrt(E A_T^2)+C E A_T, whence

    E N_T^4<=C(E A_T^2+E A_T),
    ||N_T||_4<=C alpha^(-1/2).                         (DJC4.1)

Remove the localization by the uniform bound and L2 convergence of the
compensated integral. No independence between N, M, k, or the tag is
used in the argument.

## DJC5. Exact martingale product and the full absolute cross bound

The product identity, with I initially measurable, is

    E[(M_T-I)N_T]
      =E int_0^T int k_t(w)|Delta_w U_alpha|
                int q_(T-t)(g)|Delta_w m_(T-t)(Z_(t-)+g)|dg nu(dw)dt.

Absolute integrability follows already from Cauchy--Schwarz using
E[M]_T<infinity and E A_T<infinity. The higher estimate now uses the
terminal near-binary structure:

    ||M_T-I||_(4/3)
      <=||F_T-I||_(4/3)+||M_T-F_T||_2
      <=C alpha^(3/4).

Holder's inequality and DJC4.1 make the displayed nonnegative product
at most C alpha^(1/4). Since |Delta F|<=|Delta U_alpha|, this proves
DJC1.1. This proof explicitly closes the full terminal endpoint left
open by the deterministic-budget cross bound SAP5.

## DJC6. What the exact SFC diagonal then says

Write E_F(t,h)=int p_h m_h^2. The source version of SFC, with the
continuous predictable clipping source B^F from MRP7, is

    (partial_t-partial_h)E_F=T_res^F+2 C_K+2 S_(B^F).

The source term integrated on a deterministic diagonal is at most
E TV(B^F)<=C alpha, since the posterior is bounded by one. The formula
is first tested on positive-h strips in its original weak/Dynkin
form; the usual diagonal representative is then used. The source need
not have a bounded time density.

For each fixed alpha the current itself is absolutely integrable near
the terminal diagonal. Indeed its paired covariance term is bounded
in absolute value by C h^(-1)sqrt(R(t,h)): use
|Cov(F,k|O)|<=C sqrt(Var(F|O)) and the pointwise second-score bound
|delta_w^2 m_h|<=C min(1,|w|^2 h^(-2/sigma)). Its negative readout
energy is bounded by DJC2.5. Both are integrable by DJC3.1.

At the terminal corner E_F(t,T-t)->E F(T,Z_T)^2: the posterior-risk
error tends to zero by DJC3.1, and the actual bounded clipped process
has no fixed deterministic jump and is continuous in L2 there.
Consequently the full directed identity is

    int_0^T T_res^F(t,T-t)dt
      =E F(T,Z_T)^2-E_F(0,T)+O(alpha^(1/4)).           (DJC6.1)

Its sign and baseline normalization are exactly SFC's residual k-A,
0<A<=lambda/2; the full original k remains in C_K.

Let D_I(0,T)=E I-int p_(0,T)(E[I|O_T])^2. At the two endpoints,
the original L1 tag deficit gives

    E F(T,Z_T)^2-E_F(0,T)=D_I(0,T)+O(alpha).

For the common compact receiving-law two-anchor initialization, positivity
of the fixed copy density and the nontrivial tag masses give a structural
c_T>0 with D_I(0,T)>=c_T. Hence

    int_0^T T_res^F(t,T-t)dt>=c_T-C alpha^(1/4).        (DJC6.2)

This is a quantitative finite-alpha separation of the paid LIVE cross
term from the still necessary macroscopic coefficient-revelation current.
It does not show that the latter vanishes. NBM already pays the distinct
microscopic auxiliary-horizon rectangle; that prior result is preserved.

## DJC7. Remaining mathematical obligation

The current in DJC6 contains Cov(F,k_t(w)|O_h), not Delta_w F. It can
reveal an existing tag even while the live field's actual jump changes
are very small. DJC1 pays the terms that genuinely contain the original
field increment, including the full high-order terminal layer; it does
not algebraically convert that row covariance into a crossvariation.

Any closure using DJC must still bound the coefficient-current term
under the SAME original law, or provide an independent original-law
communication argument. No forward operator or source has been moved
to a scalar reference process here.
