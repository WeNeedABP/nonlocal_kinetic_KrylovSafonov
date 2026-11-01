# Hiding the future observation clock changes heat loss to full dissipation

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: exact physical-prior convolution identity; independent audit
requested. The rational spatial current remains unpaid. No terminal
Doob prior is silently frozen, and no additional dissipation survives
after the full physical-current cancellation below.

## HFC1. Same physical law, but the observation clock is not an output label

Use actual PHYSICAL old/recent populations mu_s,nu_s at current s,
with nu_s<=K mu_s, finite masses, and their genuine chronological
weighted evolution. These weights depend only on original/A history
through s. The selected future B time/q clock on (s,t] is independent
of that history by RSG. This is sufficient for the following common
observation; independence of the physical future is not assumed.

Put ell=t-s, fix R>0 and spatial covariance epsilon I with epsilon>0,
and use the same independent Gaussian observation marks as the retained-
clock construction. For simplicity display one unit direction theta;
a finite or finite-measure angular mixture is obtained by integration.
Let nu_B(dq) be supported in (0,Q] with int q nu_B(dq)<infinity and set

    L_a=(-a theta,theta),
    G_(q,a)=Gaussian convolution of covariance tau q L_a L_a^T,
    A_a=int [G_(q,a)-I] nu_B(dq),
    phi_a(xi)=int [exp(-tau q|theta.(xi_v-a xi_x)|^2/2)-1]nu_B(dq).

The scalar tau>0 is the observation temperature. Average the future
Gaussian clock instead of retaining it as an output label. Its
deterministic convolution kernel K_ell has Fourier transform

    Khat_ell(xi)=exp(integral_0^ell phi_a(xi)da).

Thus the observed pair is

    U(s,t)=(m,n)=O_ell(mu_s,nu_s),
    O_ell=gamma_epsilon^x*p_R^v*K_ell,
    F(s,t)=H_psi(U(s,t)).                            (HFC1)

This uses the marginal law of the actual independent FUTURE clock
observation of the same current populations; it introduces no independent
physical continuation. It is not equal in general to the average of
the per-clock entropies. For a terminal Doob prior U_C that depends on
the future clock, averaging G_(Sigma_C)U_C does not give O_ell of one
fixed prior. The formulas here do not assert that reduction.

## HFC2. The hidden-clock heat term is J=L+B

For a fixed observed pair U define

    L_(q,a)(U)=H(U)-H(G_(q,a)U),
    B_(q,a)(U)=B_H(G_(q,a)U||U),
    J_a(U)=-DH(U)[A_a U].

Homogeneity and the definition of the Bregman remainder give exactly

    J_a(U)=integral [L_(q,a)(U)+B_(q,a)(U)]nu_B(dq)>=0. (HFC2)

In particular J is the full common jump entropy dissipation. For the
regularized ratio r=n/m it also has the nonnegative representation

    J_a(U)=int m(z) integral E D_psi(r(z)||r(z+sqrt(tau q)Z L_a))
                                               nu_B(dq) dz.  (HFC3)

Here D_psi(r||u)=D_log(1+r||1+u). Formula HFC3 follows directly by
changing variables in the translated linear entropy pairing; evenness
of the shift law permits either common sign convention.

At fixed positive epsilon and finite K, OFE2--5 applied to the
augmented bounded latent weight 1+b show

    J_a(U)<=C_(K,R,epsilon) mass(mu_s)(1+a^2)
                                           integral q nu_B(dq).

Thus all these terms are finite on bounded ell intervals, even for
infinite small-q activity. This bound licenses identities at fixed
parameters; it is not uniform as epsilon vanishes. Finite annular
clocks and positive regularizations can first be used throughout.

At fixed current s, physical weights do not change when t changes.
Since partial_ell K_ell=A_ell K_ell,

    partial_t F(s,t)=-J_ell(U(s,t)).                 (HFC4)

By contrast, with the clock retained, Poisson addition gives the
average of -L_(q,ell) evaluated at the conditional pair. These are
different entropy functionals, not two interchangeable expressions.

## HFC3. Exact auxiliary transport commutator

Let Z_aux,m and Z_aux,n be the vector velocity-noise fluxes of the
K_ell factor, after convolution with all other factors and the priors.
Their first moments exist because the bounded-q auxiliary noise has
finite second moment. With the Fourier convention e^(-i xi.z),

    partial_a phi_a=-xi_x.partial_(xi_v) phi_a,
    -xi_x.partial_(xi_v) Khat_ell
                          =(phi_ell-phi_0)Khat_ell.

Consequently, as distributions,

    div_x Z_aux,m=(A_ell-A_0)m,
    div_x Z_aux,n=(A_ell-A_0)n.                     (HFC5)

Let P_phys be the full observed physical-velocity transport entropy
current, and P_R the contribution of the rational velocity noise alone.
The Gaussian spatial base has no velocity component. Pairing HFC5
with DH therefore gives

    P_phys=P_R+J_0(U)-J_ell(U),
    P_R-P_phys=J_ell(U)-J_0(U).                    (HFC6)

This is the hidden-clock analogue of GHC. GHC's retained-clock
identity contains averaged heat LOSSES L; HFC6 contains full J.
The difference is not an extra free negative term: it also changes
the rational-to-physical current correction.

## HFC4. The two-time physical balance and its complete cancellation

Write C_state(s,t) for the actual physical state-jump contribution
after O_ell with the PREDICTABLE preweight at each jump, including A.
Write S_weight(s,t) for the actual RECEIVING birth/flag-growth and
continuous death terms. This is the exact convention

    G_post phi_post-G_pre phi_pre
       =G_pre(phi_post-phi_pre)+(G_post-G_pre)phi_post.

Thus the A jump covariance is included in the receiving weight term;
it is not counted again in C_state. The postweighted state convention
of the terminal Doob calculation would instead require an incoming
weight term and is not being used here. These are physical pair terms,
not terminal
Doob values at an earlier state. All actual history-dependent rows
are retained when forming their observed fluxes.

At fixed terminal t, differentiating the observation contributes
-A_ell U, hence +J_ell to entropy. The physical transport contributes
P_phys. Using HFC6 gives the exact current-time identity

    partial_s F=P_phys+C_state+S_weight+J_ell
               =P_R+C_state+S_weight+J_0.           (HFC7)

Together with HFC4, differentiation along a fixed lag yields

    d/ds F(s,s+ell)
       =P_R+C_state+S_weight+J_0-J_ell
       =P_phys+C_state+S_weight.                   (HFC8)

Thus all auxiliary dissipation cancels if the rational current is
rewritten as the full physical current. Counting J_ell as favorable
after using that rewrite would duplicate exactly the current correction.
The meaningful alternative is to retain P_R and prove a genuinely
independent signed bound for it while retaining the displayed J terms.

The exact same fixed-lag entropy endpoints must be kept after time
integration. Neither hidden-clock averaging nor HFC8 eliminates them.

## HFC5. Matching a genuine selected physical channel

Suppose the actual physical law has a fresh constant B channel whose
increment law at current s is precisely the auxiliary current row.
B changes no A flag or recent count. Common convolution commutes with
this constant state generator, so its physical state contribution is

    C_B=DH(U)[A_0 U]=-J_0(U).

Writing C_rem for the other actual state terms, HFC7--8 become

    partial_s F=P_R+C_rem+S_weight,
    d/ds F(s,s+ell)=P_R+C_rem+S_weight-J_ell.         (HFC9)

This is an exact surviving terminal dissipation in the RATIONAL-current
form. Replacing P_R by HFC6 gives instead

    d/ds F(s,s+ell)=P_phys+C_rem+S_weight-J_0,

which is simply the genuine physical selected-channel dissipation.
There is no additional kinetic coercivity proved by this change of
coordinates or labels.

A useful exact row inequality is available for a Gaussian-mixture
selected channel. Let alpha=sigma/2 in (0,1), use intensity
c q^(-1-alpha)dq on (0,Q], and let j_Q be its physical Gaussian mixture
row at temperature one. For 0<tau<=1, the auxiliary current row is

    j_Q^(tau)=tau^alpha j_(tau Q)<=tau^alpha j_Q.     (HFC10)

This is the substitution u=tau q, valid also after a common angular
mixture. Thus, if the physical selected channel is j_Q, its difference
from the colder auxiliary row is a positive even row. Let
J_0^(rem B) be the entropy dissipation of that difference. Then

    d/ds F(s,s+ell)
       =P_R+C_rem+S_weight-J_ell^(tau)-J_0^(rem B).  (HFC11)

The vertical residual has at least (1-tau^alpha) times the j_Q row.
This statement requires the actual physical selected row to be the
displayed Gaussian mixture. If the selected physical marks have been
truncated in w, the untruncated auxiliary Gaussian is not that row;
its mismatch must be retained and paid, or a different auxiliary law
must be specified. No equality with a truncated mark law is assumed.

HFC11 suggests a two-direction dissipation calculation, but it does
not bound the spatial derivative in P_R. RCC controls rational
velocity scores, not this spatial current. No estimate of that
current by a strict fraction of the two dissipations is proved here.

## HFC6. What is gained and what remains

The hidden-clock physical pair has a finite-measure entropy diagonal
by the same random approximate-identity argument as FCL, without a
terminal Doob perturbation. Its heat term is the full J, and matching
part of the genuine physical lower channel gives HFC9 or HFC11.
These formulas are derived for that entropy directly; a retained-clock
TTH formula has not been relabelled after the fact.

If F_ret(ell) is the retained-clock entropy and F_hid(ell) its
coarsening for a FIXED physical prior, convexity gives
Delta(ell)=F_ret-F_hid>=0 and Delta(0)=0. Where the fixed-parameter
derivatives are taken,

    Delta'(ell)=J_ell(U_hid)
                   -E_C integral L_(q,ell)(U_C)nu_B(dq).

There is no general pointwise sign asserted for this derivative and
no claim that the two families have the same spatial current.

The next mathematical obligation is a signed RATIONAL-current bound
in HFC11, with every physical source and time boundary retained, or
an actual auxiliary-parameter telescope that pays this current.
Switching to P_phys restores the same critical physical balance and
does not satisfy that obligation.

## HFC7. A periodic static calibration of the missing rational-current bound

There is a simple exact obstruction to a purely STATIC absorption of
P_R by the two dissipations in HFC11. This paragraph concerns a
periodic auxiliary convolution experiment, not a physical kinetic
evolution or a counterexample to the repository target. Periodize all
the preceding constant convolution kernels on the two-dimensional
torus with coordinates x,v of period 2pi, and take the normalized
uniform old probability m0. Fix 0<delta<1/2 and the recent prior

    n0=[1+delta cos(kx+v)]m0,

where k is a positive integer. The latent ratio is uniformly capped
by 3/2, independently of k. At ell=1/k and spatial covariance
epsilon_k=k^(-4), the hidden-clock observed pair is exactly

    m=m0, n=[1+c_k cos(kx+v)]m0,
    c_k=delta p_hat_R(1) exp(-epsilon_k k^2/2)
                         exp(integral_0^(1/k) phi_a(k,1)da).

Since |1-ak|<=1 on this age interval and int q nu_B(dq)<infinity,
the last exponent lies between -C/k and zero. Therefore
c_k -> delta(1+R)exp(-R)>0. This remains true for the shrinking-q
clock, whose exponent is still smaller in magnitude.

The terminal direction L_ell leaves the phase kx+v unchanged.
Consequently every terminal heat jump preserves the ratio and

    J_ell(U)=0                                    (HFC12)

exactly. The vertical dissipation is bounded uniformly in k:
psi''<=1 and |cos(theta+w)-cos(theta)|<=min(2,|w|)
give J_0(U)<=C c_k^2 int min(w^2,1)j_Q(dw). Any positive residual
subrow in HFC11 has no larger bound.

RCC's rational operator on the Fourier mode gives

    j_R=m0 c_k [R^2/(1+R)]sin(kx+v).

Thus its current is

    P_R=k c_k^2 [R^2/(1+R)]
              int sin^2(kx+v)/[2+c_k cos(kx+v)] dm0
         >=k c_k^2 R^2/[2(1+R)(2+c_k)].            (HFC13)

It grows linearly with k while the entropy and both displayed
dissipations remain bounded. In particular, even adding a fixed-h
multiple of the entropy or a mass constant does not give a
pointwise bound uniform in ell on this periodic static class.

This does not assert that these separate priors arise along one
admissible physical time evolution, nor invoke a localization to
the Euclidean target. It isolates why the exact new two-direction
balance still requires chronological information: a current tilted
Fourier mode can be aligned with the terminal heat direction and
carry a large rational spatial current. A time/age telescope or an
actual-law restriction would have to rule out or average this
configuration, rather than a static directional inequality alone.
