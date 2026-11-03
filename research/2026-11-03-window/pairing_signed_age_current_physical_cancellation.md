# Signed cancellation of the age-current commutator against physical tests

Date: 2026-11-03. Author: `/root/intrinsic_pairing`.
Status: new auxiliary signed estimate; independent audit requested.

The inverse-velocity-gap term in the old-chart age-current algebra has a
well-defined, quantitatively small NORMALIZED distribution against fixed
smooth PHYSICAL tests. Its primitive is bounded, and the true phase source
can be tested against the independent partner's fixed-time concentration.
This does not give total variation of the old-chart lift, or permission to
replace a physical test by a chart pullback with uncontrolled derivatives.

## SAC1. A general positive phase population and a conservative partner

Work in one position and one velocity dimension on a fixed buffered
interval J=[a,b], with a>0. Interior source integrals use (a,b); the
actual one-sided endpoint faces are kept separately. Let P be one
original conservative kinetic law,
mu_t=Law(X_t,V_t), X'=V. Assume its row is even in the increment and has
a uniform stable upper bound, with bounded jump size for the application
below. The actual lower bound is used through the following precise input:

    sup_x mu_t{|X-x|<=r}<=C_* r^beta,
             t in J, 0<r<=1, 0<beta<1.                 (SAC1)

This is PTC's fixed-time statement, not a time-collapsed density assertion.
In particular it applies at every deterministic time charged by a source
measure belonging to an INDEPENDENT partner.

Let nu_t be a positive phase population with the genuine balance

    (partial_t+v partial_x)nu=L_K^*nu+q,              (SAC2)

where q is a finite signed phase measure, with its actual POSTphase
convention and actual endpoint faces. In the application nu=B mu is the
FPE posterior-age population. The following bounds suffice:

    sup_(t=a,b) mass(nu_t)
       +integral_J {integral (1+|v|)dnu_t
                      +mass(nu_t) E_mu|V_t|}dt <=M,
    |q|(J x phase)<=Q.                               (SAC3)

When the row or source has additional retained marks, the same balance
is read on their genuine marked law. No independently sampled receiving
kernel is substituted.

The product calculation below may either be justified from an actual
forward--backward representation, as in FPE, or by the corresponding
weak product equation with the conservative independent partner. For
FPE the former is available and is the justification used here. It
retains every reverse-information jump and its true receiving phase.

## SAC2. The exact bounded-primitive identity

First write nu=B mu, as in the application. Take independent copies of
the original law, and set

    D=X-X',    W=V-V',    m=(X+X')/2,
    Z=(X,V),   Z'=(X',V'),
    kappa_e(D)=g_(sqrt(2)e)(D),
    K_e(D)=integral_(-infinity)^D kappa_e(z)dz-1/2.

Here g_e is the centered Gaussian density with standard deviation e.
Thus |K_e|<=1/2 and, pathwise,

    dK_e(D_t)=kappa_e(D_t) W_t dt.                   (SAC4)

Let F=F(t,m,v,v') be smooth and bounded. Assume its first t,m derivatives
and its first two velocity derivatives are bounded; these are precisely
the test functions needed in SAC4 below. Its pair generator satisfies

    |G_pair F|<=C_F(1+|v|+|v'|).                   (SAC5)

The velocity-jump part of this estimate follows from evenness, bounded
second derivatives, and the original stable upper bound. No derivative
of the measurable row is taken.

Define the SIGNED interaction

    A_e(F)=E integral_J kappa_e(D)W(B-B')F dt.

The FPE two-sided product rule applied to `K_e(D)F` gives exactly

    A_e(F)
      =[E (B-B')K_e(D)F]_a^b
       -E integral_J (B-B')K_e(D)G_pair F dt
       -integral K_e(x-x')F d(q tensor_t mu-mu tensor_t q).
                                                            (SAC6)

The notation `q tensor_t mu` means q(dt,dz)mu_t(dz'), with the actual
physical right state of the independent partner. The reverse-source
term is always evaluated at its true POSTphase. The other original law
is conservative, so there is no omitted partner source.

One can verify the sign directly in the smooth case: the time derivative
of the product `(B-B')K_e(D)F` contains the displayed interaction with a
positive sign. Moving the ordinary generator and phase source to the
other side gives (SAC6). FPE's backward-right convention gives the same
identity without a forward-semimartingale assumption on B. Its product
algebra already includes simultaneous jump effects; no extra quadratic
cross term is inserted.

Tests containing a spatially varying F have kinetic growth linear in v.
Use velocity cutoffs first; (SAC3), the bounded-jump moments of the FPE
application, and its actual weighted moment bounds in SAC5 below pay
their removal. Formula (SAC6) includes both endpoint terms. They vanish
only when the actual test is supported strictly inside J.

## SAC3. Comparing two spatial widths pays the near-diagonal source

For 0<e<=r<=1, Gaussian tails and (SAC1) imply, uniformly in x and t,

    integral |K_e(x-x')-K_r(x-x')| mu_t(dx',dv')
                                      <=C r^beta.      (SAC7)

For example the difference is bounded by a constant on |x-x'|<=r and
by a Gaussian tail at larger dyadic distances; summing the concentration
bounds proves (SAC7). The large-distance tail is covered by mass one.

Subtract (SAC6) at e and r, keeping EXACTLY the same F. The endpoint and
ordinary-generator terms cost at most C_F M; a sharper concentration
bound for those terms is not needed. In the source term, F is bounded,
the partner is independent, and (SAC7) applies at every time and phase
charged by |q|. Therefore

    |A_e(F)-A_r(F)|<=C_F [M+Q r^beta].              (SAC8)

The direct broad-width estimate uses only `kappa_r<=C/r`:

    |A_r(F)|
       <=C_F r^(-1) integral_J
          [integral |v|dnu_t+mass(nu_t)E|V_t|]dt.

For the normalized age population the last integral is uniformly
bounded, as proved below. It is included in the general hypothesis M.
Then

    sup_(0<e<=r) |A_e(F)|
                 <=C_F [M/r+M+Q r^beta].           (SAC9)

This is a signed negative-norm estimate. It is not a bound for the
integral with `|W||B-B'|` inside.

For each fixed population, (SAC6) also identifies the e->0 limit.
The primitive tends to `(1/2)sgn(D)` off D=0. Independent fixed-time
concentration excludes that diagonal for both endpoint/ordinary product
measures and `|q| tensor_t mu`. Dominated convergence in (SAC6) is
therefore legitimate. The limit is canonical against the stated
physical tests, even when a total-variation current limit is unavailable.

## SAC4. The precise bounded-moment threshold commutator

At the common positive spatial observation, write

    rho_mu=int dmu, j_mu=int v dmu,
    m_psi,mu=int psi(v)dmu, P_psi,mu=int v psi(v)dmu,
    N_mu=[[P_psi,mu,-m_psi,mu],[-j_mu,rho_mu]],
    h_mu,r=(rho_mu,<r,j_mu,<r),   psi(v)=arctan(v).

Use the same notation with nu in place of mu. All quantities at a
given observed point use the SAME Gaussian observation. The exact
commutator is

    C_e,r=N_mu h_nu,r-N_nu h_mu,r
      =(1/2)rho_mu^2 E_posterior[
          W(B-B')(-psi(v)chi'-psi(v')chi, chi+chi')],
    chi=1_(v<r), chi'=1_(v'<r).                     (SAC10)

This is twice the tag-DIFFERENCE term in the average/difference
decomposition of `N_mu h_nu,r`. It is not the already paid symmetric
sum `N_mu h_nu,r+N_nu h_mu,r`.

To test (SAC10) against a smooth compact physical vector test
Phi(t,x,r), integrate r first. The Gaussian product identity is

    g_e(x-X)g_e(x-X')
       =g_(sqrt(2)e)(D)g_(e/sqrt(2))(x-m).

Consequently the resulting F_e is the x-convolution of

    F_Phi(t,m,v,v')=integral dr {
      -Phi_1(t,m,r)[psi(v)1_(v'<r)+psi(v')1_(v<r)]
      +Phi_2(t,m,r)[1_(v<r)+1_(v'<r)] }.

It is bounded, and its required derivative bounds are controlled by
the fixed threshold support and `||Phi||_C1`, uniformly in e. For
the second velocity derivative, the derivative of a threshold primitive
is `-Phi`, then `-partial_r Phi`; no singular threshold test remains.
Thus (SAC9) applies to the exact vector commutator. When comparing e
and r, keep this SAME F_e in both primitive identities; no unpriced
change of observation posterior is made.

## SAC5. Applying the identity to the actual normalized age population

For this application retain precisely FPE/LAC's actual scalar
BOUNDED-JUMP law, finite genuine source of rate lambda, and their
incoming and receiving traces. Assume the buffered fixed-time
concentration (SAC1) on the original law. Put

    c=1/h, T_h(t)=c sum_(tau<=t) exp[-c(t-tau)],
    a_h(t,z)=E[T_h(t)|Z_t=z],
    psi_age(a)=(1+a)log(1+a)-a,
    L_c=1+log(1+lambda+c),
    B_h=(1+psi_age(a_h))/L_c, nu_h=B_h mu.

FPE supplies the actual phase balance with

    q_h=Q_h^psi/L_c,
    |q_h|(J x phase)<=C c,                           (SAC11)

including the true receiving gamma_h at every source/reverse-information
jump. The constant unweighted part of B_h is conservative. LAC gives
`sup_t mass(nu_h,t)<=C`, including the admissible endpoint faces.

There is also a uniform first-velocity-moment bound, needed explicitly
in (SAC9):

    sup_(0<=t<=T) E[B_h(t)(1+|V_t|)]<=C.            (SAC12)

Here is a payment which avoids a loss of a power of c. Conditional
Jensen and phase measurability of V give

    E[(1+|V_t|)psi_age(a_h(t))]
       <=E[(1+|V_t|)psi_age(T_h(t))].

Since `T_h(t)<=c N_T`,

    psi_age(T_h(t))
       <=T_h(t)[log(1+c)+log(1+N_T)].

Write T_h as its exponentially weighted sum over ACTUAL source events.
At one such event tau<=t, conditional bounded-jump maximal moment
estimates on its actual future and the deterministic source-count
compensator bound

    E[(1+|V_t|)log(1+N_T) | F_tau]
       <=C[1+|V_tau|^2+N_tau^2].

The source mark is bounded. Conditional expectation at the actual
stopping time followed by predictable compensation at its PREstate
therefore bounds the weighted sum by

    C lambda c integral_0^t exp[-c(t-s)]ds<=C.

The original prestate moments are uniformly bounded because the initial
phase is bounded and the actual row has bounded jumps. The same argument
without the logarithm handles the `log(1+c)` term. This proves (SAC12)
after division by L_c. It inserts no off-support Palm law and never
identifies an exceptional receiving age with a+c. Higher fixed polynomial
velocity moments are paid identically when needed for cutoff removal.

The original velocity moments also give `sup_t E|V_t|<=C`. Hence the M
and product-moment constants in (SAC9) are uniform in h, while Q<=C/h.
Multiplying (SAC9) by h gives

    sup_(0<e<=r) |h <C_h,e,Phi>|
       <=C ||Phi||_C1 [h/r+h+r^beta].               (SAC13)

For `r=h^(1/(1+beta))`, and then e->0 at EACH fixed h,

    |h <C_h,Phi>|
       <=C ||Phi||_C1 h^(beta/(1+beta)).            (SAC14)

The constant depends on the fixed physical/threshold support, the buffer,
the original structural bounds and source, but not on h or the spatial
observation. This pays the normalized SIGNED antisymmetric term against
physical C1 tests, uniformly over the admitted actual laws.

## SAC6. Relation to total pressure and the exact remaining interface

If APT's same-model ordinary-age short-slab pressure estimate is also
available, its symmetric-cross conclusion pays

    N_mu h_nu+N_nu h_mu

on one h-slab by `C[h log(1/h)]^gamma`. Summing O(1/h) slabs and THEN
including the normalization h in (SAC13) gives
`C[h log(1/h)]^gamma`, which tends to zero. There is no unnormalized
summation of h^gamma over O(1/h) slabs. Combined with (SAC14), this
would make the complete normalized pair term `h N_mu h_nu` small in
the physical C1-test norm. This consequence is conditional on applying
APT in exactly the same model; no bounded-jump/full-tail identification
is implicit.

The distinction between this result and the old-chart mass problem is
essential. A chart test pulled back to physical coordinates has the form
`Phi(S_e(t,x),r)`. Its physical C1 norm can grow with DS_e. The constants
in (SAC13) explicitly depend on that norm. Thus this note does NOT prove
a uniform normal lift of the age current through the old chart and does
not justify reversing an observation/age diagonal to obtain one.

The result can be applied to a genuinely fixed smooth physical copy test,
with its derivative cost retained. It does not identify that test's
current with EWR, prove a favorable receiving-log sign, lower-bound active
age mass, or establish spatial overlap. Full stable tails would also
require an actual extension of FPE and the weighted local-flux payment;
they are not supplied by the bounded-jump proof above.

## Provenance

Inherited balances and budgets: FPE
`../2026-11-02-window/current_full_phase_reverse_entropy_balance.md`,
blob `2e4c173f72fdad9b71a21afb867c032fc7fa156b`; LAC
`../2026-11-02-evening/entropy_logarithmic_age_source_and_chart_budget.md`,
blob `e66b02c47e844a23d47258155a76a595dac243a4`; PTC
`../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`; BCI
`../2026-11-02-evening/copy_bounded_moment_binary_current_interface.md`,
blob `6df7a4e034721f2202fc7cced87ae58b2c8909b8`.

APT is `pairing_posterior_age_total_pressure_decay.md`, frozen
`165ecd18b4a1dbc8e3698e4281919e4dd3ea7ebf`. EMD's inverse-gap debt is
`../2026-11-02-window/current_entropy_threshold_minty_mass_debt.md`,
blob `0aeedd662db594d75d37730eaaa9f16e66bfd946`.

The new content is the exact bounded-primitive signed source identity,
its source-near-diagonal concentration payment, and the quantitative
normalized physical-test estimate. The unrestricted target is unresolved.
