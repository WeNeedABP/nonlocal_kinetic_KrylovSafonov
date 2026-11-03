# Centered source ages transfer the original spatial-copy current

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: complete auxiliary comparison and current-transfer theorem;
independent audit requested. The population is the LINEAR exponential
source age. It is not the nonlinear `psi(a_h)` population used by RBE/FPE.
No favorable sign or vanishing of the original EWR current is asserted.

## CST1. Actual law, source, and the two scales

Let an existing conservative kinetic law satisfy `X'=V` in dimension d,
with cadlag V, NO continuous velocity martingale, zero symmetric-
truncation drift, and increment-even predictable row

    K_t(w)<=Lambda |w|^(-d-sigma),  0<sigma<2.

The row may depend on the entire actual past. Keep an actual finite
source channel with deterministic marked compensator

    lambda_0 dt Gamma(dw),

where Gamma is EVEN, is a probability supported in `|w|<=B`, and is a
genuine part of the unchanged original row. Write
`b2=int |w|^2 Gamma(dw)`. A fixed ball channel below the lower stable
floor is the intended application. Its actual POSTvelocity and future
are retained. The lower floor is not otherwise needed in this note.

Let `I in {0,1}` be an initial-measurable immutable label. The weak
observation comparison below needs no initial moment or phase density.
For the full signed-current realization in CST4--6, assume bounded
initial velocity, exactly as in EWR/LVM's original sharp family.

Use `eta>0` for the physical SOURCE AGE, and reserve `tau>0` for the
independent kinetic COPY horizon. Seed the age at its equilibrium mean:

    T_eta(t)=lambda_0 exp(-t/eta)
              +(1/eta) sum_(actual source s<=t) exp[-(t-s)/eta]. (CST1)

Then `E T_eta(t)=lambda_0` and
`dT_eta=-(T_eta/eta)dt+(1/eta)dN_source`.
The seed is stated explicitly: it makes the initial information face
agree with the original population. The unseeded case on a positive
time buffer is treated in CST7.

Let `mu_t^i=E[1_(I=i)delta_(X_t)]`,
`n_(eta,t)^i=E[T_eta(t)1_(I=i)delta_(X_t)]`. Their total masses over i are
1 and lambda_0, respectively. They have exactly the same normalized
initial-tag marginal at every time.

## CST2. Centered full-row comparison at one positive spatial blur

Let g be a probability density in `W^(2,1)(R^d)`, and put
`g_ell(x)=ell^(-d)g(x/ell)`. Positivity is unnecessary for this subsection.
Taylor's formula and the triangle inequality give

    ||g_ell(.+z)+g_ell(.-z)-2g_ell||_1
                         <=min(4,C_g |z|^2/ell^2).             (CST2)

Fix a terminal time t and an actual starting history at s<t, with
`u=t-s`. The focal process

    Y_r^t=X_r+(t-r)V_r,   s<=r<=t,

has exact differential `dY_r^t=(t-r)dV_r`. The continuous transport
terms cancel pathwise. Its jump is `(t-r)w`, with the original adapted
row. Applying the even generator to `g_ell(y-Y_r^t)`, then integrating
its absolute value in y, gives

    integral |L_r^Y g_ell(y-Y_r^t)|dy
      <=(Lambda/2) integral min(4,C_g(t-r)^2|w|^2/ell^2)
                                      |w|^(-d-sigma)dw
      <=C (t-r)^sigma/ell^sigma.                              (CST3)

The last integral is a finite polar integral, using sigma<2 near zero
and sigma>0 at infinity. Bounded-test Dynkin, localization and the
uniform bound CST3 therefore prove the conditional L1 estimate

    ||Law(X_t | actual starting history)*g_ell
              -g_ell(.-X_s-uV_s)||_1
                               <=C u^(1+sigma)/ell^sigma.     (CST4)

Here the notation means a regular conditional endpoint law for the
specified actual future. In particular CST4 holds after each genuine
source event using its actual POSThistory. No Markov property is needed.
There is no first-velocity-moment assumption: the focal cancellation is
pathwise, and the bounded convolution test has the uniformly integrable
generator just computed.

Disintegrate the genuine source measure by source time, PREhistory and
mark. Predictable compensation makes its PREhistory marginal exactly
`lambda_0 ds` times the original deterministic-time past law, and makes
its mark law Gamma. For the same PREhistory compare its actual postsource
future with an ordinary original future. Their ballistic starting points
are `X_s+u(V_s+w)` and `X_s+uV_s`. The incoming V_s is identical in these
two expressions. Evenness of Gamma gives the stronger averaged estimate

    ||integral g_ell(.-X_s-uV_s-u w)Gamma(dw)
                        -g_ell(.-X_s-uV_s)||_1
                         <=C_g b2 u^2/(2ell^2).               (CST5)

Thus the genuine source-cohort terminal law `nu_(s,t)` and the ordinary
terminal law mu_t satisfy

    ||nu_(s,t)*g_ell-mu_t*g_ell||_1
          <=C[b2 u^2/ell^2+u^(1+sigma)/ell^sigma].              (CST6)

The source disintegration is on the ACTUAL event measure, not an
independently invented Palm future. One can first sum over the true
source stopping times, use CST4 conditionally at each such time, and
then disintegrate. The ordinary future is drawn from the original past
conditional law at deterministic s. The argument is the centered weak
version of ACE's actual PREhistory coupling, not a comparison of strong
solutions as their initial velocities vary.

Crucially, the same proof retains I: both futures have the SAME initial
tag in their shared PREhistory. Summing the two colored L1 estimates
therefore gives CST6 on the joint observed space `{0,1} times R^d`, with
the same structural bound. An arbitrary current-state or future tag
cannot be substituted for I in this statement.

## CST3. The complete linear-age observation error is smaller than its age

Average CST6 against the true lag weight
`lambda_0 eta^(-1)exp(-u/eta)du`, `0<u<t`, and add the seeded ordinary
part. Since the ordinary comparison law is mu_t at EACH lag, its total
weight plus the seed is exactly lambda_0. The exponential moments of u
give, uniformly for all t>=0,

    delta_eta(t,ell)
      :=sum_(i=0,1)||n_(eta,t)^i*g_ell-lambda_0 mu_t^i*g_ell||_1
      <=C lambda_0[b2 eta^2/ell^2
                              +eta^(1+sigma)/ell^sigma].       (CST7)

Also `delta_eta(0,ell)=0` EXACTLY. This is an `o(eta)` estimate at each
fixed positive ell, for every sigma>0. It is stronger in this weak
observed metric than the fractional coupling/KL bound of ACE. It is not
an unobserved total-variation estimate and gives no terminal density.

Now choose the EXACT EWR spatial marginal kappa_tau of the independent
reflected stable kinetic copy, of fixed amplitude A>0. Its Fourier
transform is

    hat kappa_tau(xi)
       =exp[-A c_(d,sigma) tau^(1+sigma)|xi|^sigma/(1+sigma)].  (CST8)

Thus kappa_tau is an isotropic stable density at spatial scale

    ell_tau=[A c_(d,sigma)/(1+sigma)]^(1/sigma)
                                            tau^(1+1/sigma). (CST9)

The unit stable density has integrable second derivatives. For a direct
primary-source check, use Hou--Zhang, *Heat kernel estimates for nonlocal
kinetic operators*, arXiv:2410.18614v2, Theorem 1.1 (1.13)--(1.14) with
constant coefficient and j_v=0,1,2, followed by Lemma 1.5 (1.17) with
q=0. Integrating its joint kernel in x bounds every velocity derivative
of order at most two by `C(1+|v|)^(-d-sigma)`. Rescaling the velocity
marginal gives the unit density in CST8. This verifies precisely the
W^(2,1) input; no theorem for the original measurable row is invoked.
The relevant primary statements were opened and read on 3 November 2026:
https://arxiv.org/html/2410.18614v2 .

Consequently CST7 holds with the SAME kappa_tau as EWR, with a constant
depending on d,sigma,Lambda,A and the fixed source.

## CST4. The weighted full-row flux and spatial boundary are legitimate

This subsection justifies the actual signed-current realization, rather
than defining an artificial current by its faces. At every fixed eta,
the T_eta-weighted version of LVM holds with a finite constant C_eta.
Uniformity in eta is not needed for this existence passage; the final
current comparison below has its own uniform bound from CST7.

Choose

    max(0,sigma-1)<beta<sigma/2,     q=1+beta>max(1,sigma).

This interval is nonempty for all sigma<2. For each velocity coordinate
use LVM's odd increasing test
`psi_beta(v)=v(1+v^2)^((beta-1)/2)`. Its even-row generator is bounded,
and `v psi_beta(v)>=c |v|^q` at high velocity. The original upper maximal
estimate gives `E sup|V|^(2beta)<infinity` from bounded initial velocity.
The source count has a Poisson law and finite second moment. Since

    sup_(t<=T) T_eta(t)<=lambda_0+eta^(-1)N_source(T),

Cauchy--Schwarz pays `E sup T_eta(t)(1+|V_t|^beta)<infinity` at each eta.

For the bounded spatial primitive F used in LVM, the product formula for
`T_eta F(X)psi_beta(V)` retains the additional terms

    -eta^(-1) T_eta F(X)psi_beta(V)dt,
    +eta^(-1) F(X_source)psi_beta(V_POST) dN_source.             (CST10)

The source term uses its TRUE POSTvelocity, including the simultaneous
age/velocity jump. The original `T_eta L_K psi_beta` term already retains
the full original velocity row. Compensation of CST10 is finite because
Gamma is bounded and the original prestate beta moment is finite.
Every other term is paid exactly as in LVM. Its nonnegative transport
integrand and localization/Fatou therefore give the coordinate estimate

    E integral_0^T T_eta |V_t^j|^q 1_(|V_t^j|>=1)
                                      1_E(X_t^j)dt<=C_eta |E|. (CST11)

The low-velocity part costs at most lambda_0 T. Apply LVM's actual
time-collapsed convolution argument and its conditional-copy moment
profile to CST11. For the SAME independent stable copy one obtains

    integral_0^T E[T_eta |O_v|^q 1_(|O_x|<=R)]dt
                                      <=C_(eta,H)(1+R),
                               R>=1, 0<tau<=H.                (CST12)

The copy contribution uses only `E T_eta=lambda_0`. The exponent
`0<q-sigma<1` needed by that profile is satisfied. Thus all observed
weighted first-moment fluxes are locally integrable even when sigma<=1.
The full spatial entropy-flux boundary tends to zero at rate
`C_(eta,H) R^(1/q-1)` as the OUTPUT radius R tends to infinity, uniformly
in positive copy horizons. The colored population is dominated by the
uncolored positive one, so the same statement holds for I.

This is an un-killed argument on the original full row. It introduces no
actual velocity exit and no overshoot substitution. The legal order is:
first remove the output cutoff at each fixed eta and positive lower copy
horizon, then use the comparison below as eta and that horizon vary.

## CST5. Exact spatial reaction, information, and all four faces

Use p,q for the original observed spatial mass and I-mass, and P,Q for
the T_eta-weighted observed spatial mass and I-mass, at physical time t
and copied horizon tau. Put

    b=q/p,       B=Q/P,
    E=int q^2/p, E_eta=int Q^2/P,
    d_eta=E_eta-lambda_0 E,
    R_eta=int p(B-b)^2>=0,
    D=partial_t-partial_tau, c=1/eta.

At a source, X and I do not jump. Therefore the UNOBSERVED spatial
balances have exactly the affine reaction `c(lambda_0 mu-n_eta)` and its
I-colored version. After adding the compatible independent copy,

    D P=-div J_eta+c(lambda_0 p-P),
    D Q=-div J_eta^1+c(lambda_0 q-Q).                 (CST13)

Here J_eta and J_eta^1 are the genuine weighted observed-velocity
fluxes from CST12. Their definitions include the actual copy velocity;
equivalently they use the physical flux and the same copy regression
kernel as LVM/EWR. The original balances have zero reaction.

The quadratic perspective chain rule and the legitimate spatial cutoff
passage give

    D E_eta=W_eta-c d_eta-c lambda_0 R_eta,
    D E=W.                                         (CST14)

For clarity, the reaction calculation is exactly

    int [2B c(lambda_0 q-Q)-B^2 c(lambda_0 p-P)]
      =c(lambda_0 E-E_eta)-c lambda_0 int p(B-b)^2.

The posterior mismatch is retained with its correct sign and under the
ORIGINAL observed spatial density p. It has not been omitted or replaced
by an age-weighted expectation.

Use the same fixed weight `w(t,tau)=exp[-a(t+tau)]`, a>0, as EWR, and the
rectangle `[0,T] times [tau0,H]`, `0<tau0<H`. Write its FOUR-face functional

 B_w(f)=exp(-aT) int_(tau0)^H exp(-a tau)f(T,tau)d tau
        -int_(tau0)^H exp(-a tau)f(0,tau)d tau
        +exp(-a tau0) int_0^T exp(-at)f(t,tau0)dt
        -exp(-aH) int_0^T exp(-at)f(t,H)dt.

Since Dw=0, CST14 gives the EXACT complete-current identity

    W_(eta,w)-lambda_0 W_w
       =B_w(d_eta)+c integral_rectangle w d_eta
                        +c lambda_0 integral_rectangle w R_eta. (CST15)

Both W terms mean their genuine signed spatial-cutoff limits. All four
faces, the affine age reaction, and its posterior-refitting square are
present. In particular the initial face vanishes here because CST1's
seed gives `d_eta(0,tau)=0`, not because an initial term was discarded.

## CST6. A quantitative comparison down to a chosen lower copy horizon

Let

    delta_eta(t,tau)=sum_i ||n_(eta,t)^i*kappa_tau
                                      -lambda_0 mu_t^i*kappa_tau||_1.

The binary perspective has component derivatives in [-1,1], so

    |d_eta(t,tau)|<=delta_eta(t,tau).                 (CST16)

The ASYMMETRIC posterior square in CST15 is also paid by this SAME joint
variation. Since 0<=b,B<=1,

    lambda_0 p(B-b)^2
      <=lambda_0 p|B-b|
      <=|Q-lambda_0 q|+|P-lambda_0 p|,

and hence

    lambda_0 R_eta<=2 delta_eta.                     (CST17)

Thus no entropy-square-root loss is necessary for the reaction term.
Combining CST7, CST9 and CST15--17 gives

    |W_(eta,w)-lambda_0 W_w|
      <=|B_w(d_eta)|+3c integral_rectangle w delta_eta. (CST18)

For `0<eta<=tau0<=1`, with fixed T,H,a,A, integrate the two explicit powers:

    integral_(tau0)^H ell_tau^(-2)d tau
                                          <=C tau0^(-1-2/sigma),
    integral_(tau0)^H ell_tau^(-sigma)d tau<=C tau0^(-sigma).

The lower-copy face costs at most
`C[b2 eta^2 tau0^(-2-2/sigma)+eta^(1+sigma)tau0^(-1-sigma)]`.
Each is at most eta/tau0 times the corresponding reaction bound. The
terminal-time and upper-copy faces are bounded by the same or smaller
displayed powers. Consequently

    |W_(eta,w)(tau0,H)-lambda_0 W_w(tau0,H)|
       <=C lambda_0 [b2 eta tau0^(-1-2/sigma)
                                  +eta^sigma tau0^(-sigma)].  (CST19)

The final C is independent of the original measurable row, its phase
densities, eta and tau0. It depends only on the fixed structural upper
bound, dimension/order, source and copy data, and the fixed rectangle.
Weighted LVM was needed to define the currents, but its possibly large
C_eta does NOT enter CST19 after the legal spatial-cutoff limit.

For example, set `eta=tau0^M` with any fixed `M>1+2/sigma`. Then CST19
tends to zero as tau0 decreases to zero. This supplies a concrete
original-P/EWR current interface for the LINEAR source-age population
at the SAME physical and copied coordinates. It uses no tiny-channel
conditioning, no repeated slab sum, and no suppression likelihood.

It remains possible, and under a sharp failure necessary, that both
currents have a nonzero macroscopic signed value. This theorem transfers
that value; it does not make either current small.

## CST7. Unseeded ages and genuine deaths retain their actual extra terms

If the source age starts at zero, the observed joint variation bound has
the additional mass defect `lambda_0 exp(-t/eta)`. On a buffered rectangle
`[t_*,T] times [tau0,H]`, t_*>0, the preceding proof therefore adds at most
`C lambda_0(1+eta^(-1))exp(-t_*/eta)` to CST19. The four faces are now the
actual faces at t_* and T. On a rectangle starting at zero, its missing
initial age face is order one and must be retained; it is not covered by
the seeded conclusion.

The main theorem is for the conservative original law, so it has no
death source. If an application additionally uses genuine alive
subpopulations, their exact equations acquire their true death measures.
For the weighted population the age at a source-caused death is T_POST,
because the simultaneous source/age/death product must be completed
before removing that particle. Let the corresponding information death
functionals be F_death,eta and F_death,P, with exact removal segments at
time atoms as in SFT. Then CST15 has the additional term

    -int_rectangle w F_death,eta
                             +lambda_0 int_rectangle w F_death,P.       (CST20)

Their variations are bounded by the TRUE weighted and unweighted death
masses, respectively, times the copied-horizon weight integral. A small
unweighted death probability does not automatically pay the T_POST-
weighted death mass. Nor does CST7's conservative cohort comparison by
itself compare two differently killed future populations. Those terms
must be paid in an actual alive-law application; they are absent, rather
than discarded, in the conservative EWR comparison CST19.

## CST8. What has and has not been identified

The source-age population here is exactly `E[T_eta delta_(I,X_t,V_t)]`.
It has a closed affine source equation and retains the original immutable
I. It is not `psi(E[T_eta|phase])mu`, not an arbitrary birth-history
restriction, and not a population refitted after a change of chart.
Convolving the linear population before its binary perspective is
exactly the observation used in CST13--19.

The nonlinear RBE/FPE entropy and its posterior-gradient multiplier
remain unpaid by this result. In particular smallness of SAC's normalized
nonlinear antisymmetric physical current cannot be assigned to W_eta
without a further identity connecting those two different populations.
The result instead supplies a fully explicit, quantitative original-law
current transfer for one genuine age population, with a legal diagonal.

## Source ledger

- EWR: `../2026-11-02-evening/root_exponential_rectangle_current_reduction.md`,
  `eef042befe06f2fde5a5e206bba7b154bb39a08b`.
- LVM: `../2026-11-02-evening/trace_actual_local_velocity_moments.md`,
  `40797f3c3ec8a4a9f71d73bba2a8ce2d14f80878`, read completely for the
  weighted product extension and the exact spatial boundary passage.
- SFT: `../2026-11-02-evening/copy_spatial_flux_refitting_and_true_faces.md`,
  `7d7a4973148fe61a89157ea6101c4cb293aac211`, for genuine removal segments.
- ACE: `root_physical_age_coarse_entropy_from_source_coupling.md`, corrected
  pure-jump scope `09a30699710e351de160326ddc26c66e71ca1350`, read completely.
  Its actual PREhistory disintegration was independently reconstructed;
  CST2's centered generator estimate and CST5--6's current transfer are
  different conclusions.
- Primary copy kernel: Hou--Zhang, arXiv:2410.18614v2, Theorem 1.1,
  equations (1.13)--(1.14), and Lemma 1.5, equation (1.17), checked above.

The exact repository target is unchanged and unresolved by CST.
