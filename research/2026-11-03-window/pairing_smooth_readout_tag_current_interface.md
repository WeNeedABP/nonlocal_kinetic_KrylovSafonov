# Smooth readout tags in the bounded-moment chart

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: complete auxiliary mass/normality theorem; independent audit requested.
The base-only multiplier corollary also transfers the already paid original-U
work. A born flag or nonlinear posterior age is NOT asserted to satisfy the
smooth-tag premise.

## SRT1. Scope and the actual order of observation

Use the scalar full-tail laws and bounded readout of BCI/PAP:

    psi(v)=arctan(v),  zeta(t,v)=psi(v)-kappa(t-s),
    C(v,w)=(v-w)(psi(v)-psi(w))>=0,
    N=[[P_psi,-m_psi],[-j,rho]].

The original row is increment-even with the original stable bounds at every
0<sigma<2. In the GSL experiment each particle additionally carries its one
actual distinguished bounded source. Every genuine fidelity death is kept.
The phase law, label law, original generator, and source data are observed
together. First observe only x by a nonnegative smooth compactly supported
probability kernel phi_e; only afterward take the common time-observation
diagonal of BCI4. No cross-time crossing estimate is used.

Let b(t,x,v) be a genuine Borel readout field with 0<=b<=M. For each fixed
profile, slab, and optional copy horizon assume on the physical region used
in a compact test

    |b(t,x,v)-b(t,x,w)|<=L_psi |psi(v)-psi(w)|,
    |b(t,x,v)-b(t,x',v)|<=L_x |x-x'|.                 (SRT1)

The constants can depend on that fixed profile or copy horizon. Only L_psi
enters the limiting pressure estimate. The finite L_x is used to remove an
observation commutator BEFORE changing the profile or copy horizon. It need
not be uniform over those later limits.

The observed tagged threshold current has horizontal part

    h_b,e(t,x,a)=int b(t,y,v)1_(zeta(t,v)<a)(1,v)
                                      phi_e(x-y)nu_t(dy,dv).

Thus the tag is evaluated at its TRUE latent position y. Replacing it by
b(t,x,v) at the observed position would define a different finite-e current.

## SRT2. Exact pair bound, including the spatial commutator

At one observed base let (y,v,b) and (y',w,b') be the two independent latent
samples. With W=v-w, chi=1_(zeta(t,v)<a), chi'=1_(zeta(t,w)<a), the exact pair
contribution to N h_b is

    (W/2)(psi(v)b'chi'-psi(w)b chi, b chi-b'chi').     (SRT2)

This is BCI3 with the actual field values substituted for the tag. Splitting
into (b+b')/2 and b-b', and integrating over |a|<=L, gives

    int_(|a|<=L)|pair| da
       <=C_L[M C(v,w)+|b-b'||W|]
       <=C_L[(M+L_psi)C(v,w)+L_x|y-y'||W|].         (SRT3)

The first line is the full two-component estimate; no factor |v| or |w| is
discarded. In particular the tag-difference term above both readout endpoints
is now paid by L_psi C. No same-color crossing count is invoked.

Let J be a compact observed spatial interval. The overlap identity and the
support of phi_e bound the last contribution on J by

    C L_x E int_I 1_(X_t,X'_t in J^+)
             e g_e(D_t)|W_t|dt,
    D=X-X', W=V-V', g_e=phi_e*check(phi_e),            (SRT4)

where J^+ is one fixed compact enlargement for small e. Since phi is compact
and smooth,

    e g_e(D)<=C 1_(|D|<=C e).

Every path D is absolutely continuous with derivative W. The elementary
level-set property of an absolutely continuous function says

    W=0 for Lebesgue-a.e. t in {D=0}.                (SRT5)

For example, at almost every density point of that level set where the
derivative exists, its difference quotients along the level set force the
derivative to be zero. Consequently the integrand in SRT4 tends to zero
dt d(P x P')-almost everywhere. It is dominated by

    C 1_(X,X' in J^+)(|V|+|V'|).

BCI1's bounded-test local transport estimate makes this integrable at EVERY
stable order. Independence and the bounded total masses reduce it to the
two individual integrals E int 1_(X in J^+)|V|dt. The actual finite forced
increments are paid exactly as in BCI1. A global first velocity moment is
neither used nor concluded. Dominated convergence therefore proves

    spatial commutator in SRT4 ->0.                 (SRT6)

In particular, on compact base/threshold strips,

    limsup_(e->0) int |N_e h_b,e|
       <=C_L(M+L_psi) limsup_(e->0) int Cov_e,       (SRT7)

with the pressure on the right allowed on the whole spatial line. This is
an integrated mass estimate, hence is valid after the forward chart push:
the image Jacobian cancels in the mass integral exactly as in BCI/EMD.

## SRT3. An immutable label times a smooth tag

For a fixed immutable label i let q=1_(I=i)b(t,x,v). The actual two-sample
difference satisfies

    |q-q'|<=M 1_(I!=I')
              +L_psi |psi(v)-psi(w)|+L_x|y-y'|.     (SRT8)

The same proof gives

    limsup_e int |N_e h_(i b),e|
       <=C_L[(M+L_psi) Pi_psi + M A_opp],           (SRT9)

where Pi_psi is the actual whole monotone-pressure mass and A_opp is the
actual opposite-immutable-label linear tube clock. Only the latter uses
FSG/GCR clearance. Equal-label tag differences are paid by SRT1, not by an
unproved equal-label crossing count.

For buffered GSL slabs I=[s,s+ell h], PAP's positive-age left law and genuine
individual fidelity stops give, at fixed K,

    limsup_e int |N_e h_(i b),e|
                   <=C_(K,L)(M+L_psi) h^gamma,
    gamma=beta sigma/(beta+sigma)>0.                (SRT10)

Without the immutable label the constant K and A_opp are unnecessary;
SRT7 uses just PAP's un-killed monotone-pressure estimate. The same bounds
hold along BCI's time-after-space diagonal. At fixed e, b is bounded and
the tagged first moment is locally L1; Bochner time-convolution continuity
and the explicit moving-threshold correction give the same product
convergence as BCI10. The common true source and endpoint data are retained.

For any bounded receiving profile U at the tested physical threshold,

    int |(U-i)N h_(i b)|
          <=C_(K,L)(||U||_infty+1)(M+L_psi)h^gamma. (SRT11)

This is specifically the pressure-amplified intermediate-receiver term.
It has no derivative of U and no smoothness assumption on the original row.

## SRT4. Smooth velocity tags have an explicit threshold boundary

This paragraph records what normality requires; smoothness of b does not
silently make its weighted PHASE source a finite measure. Suppose now that
b(t,x,v)=btilde(t,x,zeta(t,v)) is C1 in (t,x), C2 in its last variable, with
bounded relevant derivatives on the localized strip. Let

    D_K=partial_t+v partial_x+L_K,
    eta_a(t,v)=(a-zeta(t,v))_+,
    Gamma_K(b,eta)=int [b(v+w)-b(v)]
                         [eta(v+w)-eta(v)]K(t,x,v,w)dw.

At the same time and base, the exact product identity is

    D_K(b eta_a)-b D_K eta_a
                     =(D_K b)eta_a+Gamma_K(b,eta_a). (SRT12)

The original-row weighted threshold current has vertical part
-int b D_K eta_a dnu. The natural product-tested current instead has
-int D_K(b eta_a)dnu. Their difference is the PURE VERTICAL current

    C_b(t,x,a)=int [(D_K b)eta_a+Gamma_K(b,eta_a)]dnu. (SRT13)

Differentiating in threshold, in distributions, gives

    partial_a C_b
      =int [(D_K b)chi_a+Gamma_K(b,chi_a)]dnu.       (SRT14)

Both C_b and partial_a C_b have finite local mass. Indeed the bounded
readout satisfies int |Delta zeta|^2 K dw<=C. Thus

    int da int |Delta b| |chi_a(v+w)-chi_a(v)| K dw
         <=L_psi int |Delta zeta|^2 K dw<=C L_psi. (SRT15)

The D_K b term is bounded by a constant times 1+|v| on compact x; BCI's
local transport pays it. For C_b itself, |Delta eta_a|<=|Delta zeta| gives
the same quadratic-jump bound, while eta_a is bounded on compact thresholds.
Time localization and spatial cutoffs add their usual finite local faces.

Applying the genuine forward product rule to b eta_a gives the exact
boundary of the natural current. Every selected extra source uses
b_post eta_post-b_pre eta_pre and every genuine death uses its TRUE
posttime value; the initial and terminal b values are also retained.
SRT13--15 then give the boundary of the original-row weighted current.
This supplies a finite NORMAL threshold current at fixed h. It does not
assert finite total variation of the unintegrated weighted PHASE source.

At common positive observation, push this entire current and entire
boundary through the OLD population's corrected chart. SRT7/SRT9 pays its
horizontal mass, the original positive vertical mass is bounded by M times
the old vertical mass, and SRT14 pays its boundary. Hence the ordinary
localized normal-current compactness applies. The inherited actual
inverse-map and physical-mark convention remains unchanged. This is a
smooth-tag lift in the old chart, not an arbitrary positive-subcurrent
lifting theorem.

## SRT5. Base-only smooth multipliers transfer the full original-U work

There is a particularly clean complete work corollary when b=b(t,x) is
independent of velocity and threshold. The limiting current is exactly

    T_hat_(i b)=(b composed with G) T_hat_i,          (SRT16)

where G is the actual inverse chart. To identify this equality one can
remove the physical observation commutator using SRT4--6; its vertical
part is bounded by L_x e times the paid vertical mass. The true boundary
is the product-rule boundary, including the b-gradient term. No source
face or derivative term is deleted.

For the intrinsic original profile U_hat=U composed with G, distributional
product rules give the exact cancellation

    div(U_hat T_hat_(i b))-U_hat div T_hat_(i b)
       =(b composed with G)
                   [div(U_hat T_hat_i)-U_hat div T_hat_i]. (SRT17)

Thus FCW11 applies with the test (b composed with G)Phi. This use of a
Lipschitz composite can equivalently be performed at every positive common
observation, with its smooth inverse G_e and its uniform inverse-Lipschitz
bound, before taking the fixed-profile observation limit. The difference
between the true tagged current and this multiplier current has vanishing
mass: besides SRT4--6 its average-tag part is O(L_x e) times the paid
pressure, its clock/density and local transport parts are O(L_x e), and its
vertical part was estimated above. At a fixed original classical U the
derivatives of U composed with G_e are uniformly bounded on compacts, so
this vanishing current mass also gives vanishing work difference. The
usual normal-current product calculus then identifies SRT17. This avoids
assuming that G itself is C1. The inverse chart is uniformly Lipschitz in
the fixed-stop construction, so a fixed C1 base multiplier costs its bound

    C_b=M+Lip_(t,x)(b) Lip(G).

In the same normalized interior time localization as FCW,

    |<W_(i b),Phi>|
       <=C_b [C_K h^gamma+C Delta^kappa/h+C Delta+C/K]
                                                    ||Phi||_(C1),
    kappa=sigma/(2+3sigma).                         (SRT18)

If b or its derivatives depend on an auxiliary copy horizon, those costs
must be balanced explicitly against Delta, h, and K. Observation is removed
first at each fixed parameter choice. In particular a fixed positive copy
horizon with finite posterior log-gradient is eligible; sending that
horizon to zero without paying C_b is not an implication of this theorem.

For genuinely velocity-dependent b, SRT11 pays the horizontal pressure
part and SRT12--15 supplies normality. A full original-U work estimate must
also price the receiving-U pairing with the explicit commutator boundary
SRT14. That additional fidelity estimate is not asserted here.

## SRT6. Exclusions and precise next use

An actual born flag can differ between two paths of the SAME immutable
color with equal or arbitrarily close velocities. It has no SRT1 bound.
Finite differences or layer-cake decompositions of age into such flags do
not create that bound. Likewise the actual nonlinear posterior entropy
psi_age(a_h) is not known to be Lipschitz in arctan velocity.

The useful new interface is therefore exact: a copy/posterior feature that
is a bounded, physically smooth base readout can multiply FCW directly;
a smooth arctan-velocity readout has the full old-chart mass and normality
payment plus the explicit remaining receiver-commutator term SRT14.
No original-P/EWR identification, favorable signed entropy gain, or
unrestricted Holder conclusion follows without its separate argument.

## Frozen dependencies and provenance

- BCI: ../2026-11-02-evening/copy_bounded_moment_binary_current_interface.md,
  blob 6df7a4e034721f2202fc7cced87ae58b2c8909b8; exact pair algebra, local
  transport, actual finite source handling, and observation diagonal.
- PAP: root_positive_age_full_tail_pressure_decay.md,
  blob a647e4ba5665a03d624542c73d6998209e75d812; positive-age short-slab decay.
- FCW: pairing_full_tail_original_profile_chart_work.md,
  blob 4056a32baa45ec70136b587e86261f649df4bb17; complete paid binary work.
- EMD: ../2026-11-02-window/current_entropy_threshold_minty_mass_debt.md,
  blob 0aeedd662db594d75d37730eaaa9f16e66bfd946; the inherited arbitrary-tag
  obstruction, retained here rather than declared removed.

Root suggested the arctan-Lipschitz readout scope. The new observation
commutator payment, explicit smooth-tag threshold boundary, and precise
base-multiplier work transfer are derived in this note.
