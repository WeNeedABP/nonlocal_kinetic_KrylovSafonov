# The actual all-order source-slab limit in the bounded-moment chart

Date: 2026-11-03. Author: `/root/entropy_gate`.
Status: auxiliary actual-law limit; independent audit requested.

This gives the ASL/SLC diagnostic in BMC's full-tail chart for EVERY
0<sigma<2, without a global velocity or position moment. The chart
and entropy limits are Lipschitz, but their velocity distribution
is still a nontrivial mixture and the signed source work still survives.

## ABL1. Actual restarted source law, with no moment assumption

Fix a deterministic time s at which the original actual spatial law
rho_s is nonatomic. Keep the entire increment-even stable upper row.
Restart the genuine even annular age at s and use LMT's positive-floor
path density on [s,s+ell h]. Its density/flag argument uses only the
finite source count and remains valid without a global V moment.
Write lambda for the source rate, Gamma for its bounded probability
mark law, C>=1+lambda exp(ell), M=C-lambda and

    D(theta)=C-lambda e^theta,       theta=(t-s)/h.

The honest Q_h law has initial phase mu_s and one distinguished
source, or none, with the same distribution as ASL2:

    P(vartheta in dtheta,W in dw)
                 =lambda e^theta dtheta Gamma(dw)/M,
    P(vartheta=infinity)=D(ell)/M.                    (ABL1)

The time/mark is independent of the initial phase. After that
distinguished source the original selected future is used.

Remove only its physical velocity jump. The remaining increments
have the original predictable even upper row. The actual maximal
tail estimate gives

    P_Q(sup_(theta<=ell)
       |V_(s+h theta)-V_s-W 1_(vartheta<=theta)|>r)
                              <=C min(1,h r^(-sigma)). (ABL2)

For sigma<=1 this remainder is NOT called an integrable velocity
martingale. The even compensated-small-mark/finite-large-mark
maximal estimate is the one used here. In particular its maximum
tends to zero in probability. Since V_s is finite almost surely
and the distinguished mark is bounded,

    sup_theta |X_(s+h theta)-X_s| ->0 in probability.  (ABL3)

Both assertions are uniform in theta. No expectation of absolute V
or X was used.

## ABL2. Bounded cumulative functions and the explicit phase limit

Put psi(v)=arctan(v). For any bounded Lipschitz readout f, including
psi and every compact smooth eta, define

    F_f(x)=E[f(V_s)1_(X_s<=x)],
    F_(f,Gamma)(x)=E[int f(V_s+w)Gamma(dw)1_(X_s<=x)].

Let omega(delta)=sup_x rho_s([x-delta,x+delta]). Nonatomicity gives
omega(delta)->0. ABL2, boundedness of f and the position-indicator
comparison imply, uniformly over theta and x,

    C_(f,h)(theta,x)
       ->P_f(theta,x):=D(theta)F_f(x)
                          +lambda(e^theta-1)F_(f,Gamma)(x).       (ABL4)

For f=1 the limit is M F_1(x), independent of theta. An explicit
error bound is the sum of a bounded-readout increment error,
omega(delta), and P(sup|X-X_s|>delta). The increment error tends
to zero by integrating min(1,C h r^(-sigma)) over 0<r<1.
Thus it has orders O(h), O(h log(1/h)), or O(h^(1/sigma)) when
sigma<1, sigma=1, or sigma>1, respectively.

The full phase limit, against bounded continuous tests, is

    nubar_theta=D(theta)mu_s
             +lambda(e^theta-1)(mu_s *_v Gamma).      (ABL5)

All velocity families are tight here: the initial phase is fixed,
the forced mark is bounded, and ABL2 is uniform. Hence no compactified
endpoint mass is being discarded. If mu_s has the ordinary graph
v=u_s(x), then ABL5 is nonmonokinetic for theta>0 and diffuse Gamma,
even when every fixed-h tilted law has the original whole graph.

## ABL3. Local first transport disappears on the shrinking slab

This step replaces every use of a global first moment. Let g be a
fixed nonnegative smooth compact spatial test, F its bounded
primitive, and write in the honest flagged law

    d psi(V)=dN+a_0 dt+dJ-star.

The residual generator gives |a_0|<=C_psi, N has integrable quadratic
variation, and J-star is the one actual distinguished psi increment,
whose total variation is at most 2||psi||_infinity. Apply the product
rule to F(X)psi(V), and subtract the same identity with F(X_s) in
place of F(X). The exact expected transport becomes

    E int_s^t g(X_r)V_r psi(V_r)dr
      =E[(F(X_t)-F(X_s))psi(V_t)]
       -E int_s^t (F(X_r)-F(X_s))a_0(r)dr
       -E sum_(tau<=t)(F(X_tau)-F(X_s))Delta J-star_tau. (ABL6)

Localization and nonnegativity first pay this integral, as in BMC2.
Because F is bounded and uniformly continuous, ABL3 makes every
term on the right tend to zero. Thus on every compact spatial set

    int_s^(s+ell h) int v psi(v)nu_h ->0,
    int_s^(s+ell h) int |v|nu_h ->0.                  (ABL7)

The second assertion uses |v|<=1+(4/pi)v psi(v) and the O(h) mass
occupation. These are local spacetime conclusions, not global V
moments at a fixed time.

## ABL4. The bounded-monotone pair pressure also disappears

Take two independent Q_h paths and put

    D_t=X'_t-X_t, W_t=V'_t-V_t,
    Z_t=psi(V'_t)-psi(V_t).

Let k_e be the correlation kernel of a common compact smooth spatial
observation, and let Phi_e be its cumulative. This is an even positive
unit-mass approximate identity. Uniformly in e,

    |Phi_e(r+d)-Phi_e(r)|<=C min(1,|d|/|r|), r!=0.    (ABL8)

The proof is the same scale derivative bound as ASL15; compact
smooth correlations have sup_z |z|k(z)<infinity.

The exact bounded-test pair decomposition is

    dZ=dN_0+a_0 dt+dJ-star,

where |a_0|<=2C_psi and J-star has at most two bounded actual jumps.
Subtract the product identity with the INITIAL factor Phi_e(D_s)
from that with Phi_e(D_t). This gives

    E int_s^t k_e(D_r)W_r Z_r dr
      =E[Z_t(Phi_e(D_t)-Phi_e(D_s))]
       -E int_s^t (Phi_e(D_r)-Phi_e(D_s))a_0(r)dr
       -E sum_(tau<=t)(Phi_e(D_tau)-Phi_e(D_s))Delta J-star_tau.
                                                               (ABL9)

The transport integrand is nonnegative because psi is increasing.
Bounded products and actual finite jump variation justify the
localization/Fatou argument without a first velocity moment.
Crucially, the leading forced-source terms are SUBTRACTED exactly,
not estimated by a nonvanishing O(1) bound.

For R above the fixed annular mark bound, the probability that either
path reaches velocity magnitude above R is at most

    2 rho_s^V(|v|>R/3)+C h R^(-sigma),

with harmless fixed changes in constants. On its complement the
position difference changes by at most C_ell h R. Also
P(|D_s|<=delta)<=omega(delta). Thus ABL8--9 give

    sup_e E int_s^(s+ell h) k_e(D_t)W_t Z_t dt
      <=C[omega(delta)+rho_s^V(|v|>R/3)
                          +h R^(-sigma)+hR/delta].    (ABL10)

Take R=h^(-1/4), delta=h^(1/4). Every term tends to zero. The exact
posterior pair formula therefore proves

    sup_e int_s^(s+ell h) int_R
       [rho_e P_(psi,e)-j_e m_(psi,e)]dx dt ->0.       (ABL11)

The common finite mass factor M-squared divided by two is absorbed
in the constant. Tonelli and ABL9 first prove finiteness of the
nonnegative pair integral, even if global first moments are infinite.
Local moment fields are legitimate by BMC2. As in ASL/FSL, common
time observation is removed at each fixed h before this spatially
uniform estimate is used. No arbitrary simultaneous diagonal is claimed.

## ABL5. The explicit limiting bounded-moment chart

Use BMC with A0=A/h, where A is a fixed sufficiently large constant.
Its short-slab forward chart tends uniformly on compact x sets to

    y_1=A theta-P_psi(theta,x),
    y_2=x+M F_1(x).                                  (ABL12)

Let g invert the second coordinate and let

    r(y_2)=(1-g'(y_2))/M,       0<=M r<=1.

The monotone marked change of variables sends rho_s to r dy_2.
Write

    g_f(theta,x)=lambda e^theta
                                  [F_(f,Gamma)(x)-F_f(x)],
    a_bar(theta,x)=A-g_psi(theta,x)>1.                (ABL13)

The original-row compact generator term in G_psi,h is O(1), whereas
its distinguished-source term divided by c tends uniformly to
g_psi. This follows from the same bounded-readout CDF comparison
applied to the ORIGINAL pre-source law. Consequently A can be fixed
so the displayed lower bound holds throughout the slab.

For every y in the limiting strip there is a unique theta=Theta(y)
solving its first equation. This clock is Lipschitz:

    partial_1 Theta=1/a_bar,
    |partial_2 Theta|<=||psi||_infinity/a_bar.         (ABL14)

The second bound follows because the y2 derivative of
P_psi(theta,g(y2)) has magnitude at most ||psi|| M r.
No initial velocity moment enters it.

When mu_s is a graph, the limiting RESCALED occupation is

    ntilde_y(dv)=[r(y_2)/a_bar]
       [D(Theta)delta_(u_s(g(y_2)))(dv)
          +lambda(e^Theta-1)Gamma(dv-u_s(g(y_2)))].    (ABL15)

The ordinary velocity mixture persists. The compact entropy potential
is c_eta(y)=P_eta(Theta(y),g(y_2)); it is Lipschitz, and

    Jac(Theta,c_eta)=int eta(v)ntilde_y(dv).           (ABL16)

Thus even UNIFORM Lipschitz chains and a noncritical normalized clock
do not replace this distribution by a single velocity graph.

## ABL6. Whole current, source and work in this chart

Use BMC's ORIGINAL-row threshold zeta=psi(v)-kappa(t-s), and the same
smooth interior time, chart and compact threshold localization as
BMC9. The vertical mass is O(h). The second horizontal single term
vanishes locally by ABL7. The symmetric pair term vanishes by ABL11.
Only the term a_h rho_a remains, with a_h/c tending to a_bar.

For graph initial law set u=u_s(g(y_2)) and

    J_a(y)=r(y_2)[D(Theta)1_(psi(u)<a)
        +lambda(e^Theta-1)Gamma{w:psi(u+w)<a}].        (ABL17)

The entire limiting current is e_1 J_a dy da. Its true source is

    partial_1 J_a
       =[lambda e^Theta r/a_bar]
          [Gamma{w:psi(u+w)<a}-1_(psi(u)<a)].          (ABL18)

The shift kappa h theta tends to zero in this limit; at finite h its
time derivative is fully retained by BMC17. All cutoff derivatives
are kept. The limiting vertical cutoff term is zero because its
finite-h total mass is O(h), not because it was omitted.

Uniform Lipschitz whole-product passage identifies the compact
entropy work, before multiplication by the same retained cutoff, as

    J_a(y) g_eta(Theta,g(y_2))/a_bar dy da.            (ABL19)

This is generally nonzero, exactly as in SLC. It is the explicit
signed source contribution of the frozen-position annular channel.

## ABL7. Precise consequence

The construction keeps every original small and large velocity mark,
uses no global V or X moment, and pays the all-order local transport
and bounded-monotone pressure passages. It strengthens the actual
limit diagnostic to BMC's full scope. It does not turn the born-only
history into a positive normal subcurrent, or provide the missing
receiving-log estimate. The enhanced source rate grows as 1/h and
the normalized transport degenerates, so this is not a counterexample
to the original stable-row target.

Dependencies: LMT's exact count-density/flag construction; ASL/SLC
for the restarted-law limit structure; BMC
`0374640cb5ac478f3fd0e12196447fd1d4e34107`, audited in
`entropy_audit_bounded_monotone_moment_chart.md`
`8045de71014bb01a32806cba4b7de2a1479345cf`; and the inherited
predictable even-row maximal tail estimate. The new all-order
bounded-product subtractions ABL6 and ABL9 are displayed in full.
