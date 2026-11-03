# A bounded-monotone-moment chart for the full row at every order

Date: 2026-11-03. Author: `/root/trace_geometry`.
Status: auxiliary theorem; independent audit requested.
The chart is NOT a gradient of a convex potential. Its positive
determinant and uniformly Lipschitz inverse are proved directly.
No global velocity or position moment is required.

## BMC1. Actual-law scope and bounded entropy data

There is one position and one velocity. On a finite actual slab let
nu_t have constant finite mass M and an actual path representation
with continuous `X_t=X_s+integral_s^t V_r dr` and cadlag V. Assume
every-time nonatomic spatial marginals and narrow continuity,
including the genuine two endpoint laws. The original full row is
increment-even, with

    0<=K(t,x,v,w)<=Lambda |w|^(-1-sigma),  0<sigma<2.   (BMC1)

Keep its entire increment line. Allow the original-row phase equation
to have a finite signed source Q. For every compact smooth velocity
eta, and for the particular bounded smooth test psi below, assume
the complete entropy source has a time-density bound

    s_eta=integral L_K eta nu_t dt+integral eta Q,
    |s_eta(t,.)|(R)<=A_eta.                           (BMC2)

The actual bounded process psi(V) is a semimartingale whose drift has
integrable total variation and whose martingale part has integrable
quadratic variation on the slab. These are paid for the original
full stable upper row, and for the actual LMT/PCT/GSC finite-annular
source constructions: psi and its first two derivatives are bounded,
and the additional distinguished source has finite expected count.
The source bounds in their original-K formulation remain explicit.
One does not infer existence of a whole-graph law from a phase equation.

Fix once and for all

    psi(v)=arctan(v),             B=pi/2.

This is odd, bounded, and strictly increasing. It satisfies

    v psi(v)>=0,
    |v|<=1+(4/pi) v psi(v).                           (BMC3)

## BMC2. Local transport moments without a global first moment

For a nonnegative compact spatial test phi take its bounded primitive
`F(x)=integral_(−infinity)^x phi`. Apply the actual product rule to
`F(X_t) psi(V_t)`. Its streaming term is

    integral phi(X_t) V_t psi(V_t)dt>=0.

The endpoint product is bounded by `B ||phi||_1`. The drift term is
bounded in expected absolute value by `||phi||_1` times the paid
total drift variation. The bounded martingale integrand is paid by
the stated quadratic-variation bound. Localization, Fatou, and then
monotone convergence prove

    integral_s^b integral_(x in E) v psi(v)nu_t(dx,dv)dt
                      <=C |E|                       (BMC4)

for spatial Borel E of finite Lebesgue measure. Hence both

    P_psi=integral v psi(v)nu,
    j=integral v nu

are locally finite spacetime measures; the latter follows from BMC3.
No assertion that `integral |v|nu_t` is globally finite is needed.

Let

    F_rho(t,x)=integral_(y<=x)nu_t(dy,dv),
    C_psi(t,x)=integral_(y<=x)psi(v)nu_t(dy,dv),
    m_psi=integral psi(v)nu,
    G_psi(t,x)=integral_(y<=x)s_psi(t,dy).

The exact cumulative balances are

    partial_t F_rho=-j,        partial_x F_rho=rho,
    partial_t C_psi=G_psi-P_psi,
    partial_x C_psi=m_psi.                            (BMC5)

There is no integration constant from spatial infinity in BMC5.
For example apply the actual bounded spatial-CDF test to X; its
streaming derivative is paid by the local |V| estimate. For C_psi
apply the same product rule with a smoothed CDF: the bounded entropy
source and BMC4 pay its two drift terms directly. Then remove the
spatial smoothing. This proves BMC5 in distributions without
integrating an unbounded global flux from minus infinity.

The two cumulatives are bounded by M and BM. On the actual nonatomic
slab they are continuous, with a uniform modulus on compact buffered
subslabs. No first position moment is needed for either cumulative.
The exact mass balance in BMC5 follows from the ACTUAL path
representation with X'=V and the paid local flux, not merely from
constant total mass. In particular the signed Q in this constant-mass
core has zero LOCAL base-mass projection. Nonconservative weighted
populations require the separate G_1 correction to this chart.

## BMC3. Common observation and the exact determinant

Free stream the TRUE endpoint laws outside the actual slab. For these
auxiliary extensions psi(V) is constant, and the preceding product
rule still pays local P_psi. Exterior spatial focusing is allowed.
All cumulative functions remain bounded; their entropy sources are
zero there. Use common positive compact base smoothing of the phase,
generator flux, entropy/source fields and cumulatives. Suppress the
observation index below.

Choose a constant `A0>=2(1+A_psi)` and define the smooth map

    S(t,x)=(A0(t-s)-C_psi(t,x), x+F_rho(t,x)).          (BMC6)

Writing `a=A0-G_psi`, its derivative is

    DS=[[a+P_psi,-m_psi],[-j,1+rho]],
    a>=A0/2>=1.                                      (BMC7)

The bounded monotone moment covariance is

    COV=rho P_psi-j m_psi
       =(1/2)int int (v-w)(psi(v)-psi(w))nu(dv)nu(dw)
       >=0.                                          (BMC8)

All terms are finite at positive common observation. Therefore

    J=det DS=a(1+rho)+P_psi+COV>=1.                   (BMC9)

This determinant is the source of coercivity. DS need not be
symmetric, nor is its symmetric part asserted positive.

## BMC4. Global smooth inversion and the limiting actual chart

For fixed t first invert the increasing onto function
`x -> x+F_rho(t,x)` and call its inverse Q(t,y2). Define

    Z(t,y2)=A0(t-s)-C_psi(t,Q(t,y2)).

Exact differentiation gives

    partial_t Z=a+(P_psi+COV)/(1+rho)>=1.              (BMC10)

Moreover Z differs from A0(t-s) by at most BM. Thus it is increasing
onto the real line for each y2. This proves that S is a global
smooth diffeomorphism by two scalar inversions.

Its inverse G has derivative

    DG=J^(-1)[[1+rho,m_psi],[j,a+P_psi]].              (BMC11)

The first row is bounded by 1 and B. By BMC3,
`|j|<=rho+(4/pi)P_psi`; BMC9 therefore bounds the second row too.
Consequently G is globally Lipschitz with a constant depending only
on the fixed readout psi, independently of observation and A0.

The inverse preimages of compact sets are bounded, since S differs
from `(A0(t-s),x)` by bounded cumulative functions. A subsequence
G_n converges locally uniformly to a Lipschitz G. On the actual
nonatomic slab, S_n converges locally uniformly to the continuous
map S given by BMC6, so

    G(S(t,x))=(t,x).                                  (BMC12)

In particular this actual forward chart is injective and its inverse
is Lipschitz. No continuity of the exterior focusing extension is
needed; G there is the selected Lipschitz inverse limit. All source
and current conclusions below are localized to the actual slab or
carry its genuine time faces explicitly.

## BMC5. Uniform compact-entropy Lipschitz chains

For compact smooth eta let C_eta be its physical spatial cumulative
and G_eta its complete cumulative entropy source. Write
`rho_eta=int eta nu`, `j_eta=int v eta nu`.
The observed cumulative gradient is `(G_eta-j_eta,rho_eta)`.
For `c_eta=C_eta composed with G`, the adjugate yields

    partial_1 c_eta
       =[G_eta(1+rho)-j_eta+j rho_eta-rho j_eta]/J,
    partial_2 c_eta
       =[G_eta m_psi+a rho_eta
                        +P_psi rho_eta-m_psi j_eta]/J. (BMC13)

Both pair terms are controlled by COV. To see this, write
`eta(v)=f(psi(v))`, with f extended by zero at the endpoints of
the bounded psi range. Compact support of eta gives

    Lip(f)<=sup_v |eta'(v)|/psi'(v)<infinity.

Thus

    |eta(v)-eta(w)|<=Lip(f)|psi(v)-psi(w)|,
    |psi(v)eta(w)-psi(w)eta(v)|
       <=[B Lip(f)+||eta||_infinity]|psi(v)-psi(w)|.   (BMC14)

The symmetric formulas for the two pair numerators in BMC13 have
the common factor (v-w)/2. Hence their absolute values are at most
C_eta COV. The single compact-entropy moments are bounded by C_eta rho.
Using BMC9 gives

    ||grad c_eta||_infinity
                   <=C_eta[1+A_eta/A0].              (BMC15)

This estimate is uniform in observation scale. It identifies the
actual C_eta composed with G on the actual chart image, with the
canonical Lipschitz fiber extension elsewhere. It uses no global
velocity moment and no velocity cutoff of the original process.

## BMC6. A positive vertical current with a bounded readout threshold

For all sigma, the ordinary unbounded velocity hinge has an infinite
large-mark generator when sigma<=1. Do not use it. Instead fix

    kappa>=sup_(t,x,v) L_K psi(t,x,v),   kappa>=0,
    zeta(t,v)=psi(v)-kappa(t-s),
    g_a(t,v)=(a-zeta(t,v))_+ .                         (BMC16)

The original full-row upper bound pays this finite kappa. With
`chi_a=1_(zeta<a)`, the exact convex-composition identity is

    W_a(v):=(partial_t+L_K)g_a(t,v)
       =(kappa-L_K psi(v))chi_a(v)+E_a(v)>=0,         (BMC17)

where E_a is the nonnegative jump Bregman term of the hinge as a
function of the bounded readout. Its threshold integral is
`(1/2)int |psi(v+w)-psi(v)|² K dw`. The latter is uniformly finite
for EVERY 0<sigma<2, since the squared difference is bounded by a
constant times min(|w|²,1). Therefore on any compact threshold strip,

    int_(−L)^L W_a(v)da<=C_(L,psi,kappa,sigma),        (BMC18)

uniformly in the original velocity. The shifted readout is used only
in the test coordinate. All original phase dynamics, including every
large mark, remain unchanged.

Define the ORIGINAL-row threshold current

    T=(rho_a,j_a,-mathcal W_a),
    rho_a=int chi_a(v)nu(dv),
    j_a=int v chi_a(v)nu(dv),
    mathcal W_a=int W_a(v)nu(dv).

The distributional identity, with true time and spatial faces, is

    div T=Q(zeta<a)da.                                (BMC19)

One may verify it after integrating a against a smooth compact
threshold test. The resulting velocity function is bounded with
bounded derivatives; its explicit time derivative retains the
kappa term in BMC17. Its transport is locally integrable by BMC4.
Thus no pointwise value of a singular hinge generator is assigned
at an exceptional phase. The vertical component is nonpositive.

## BMC7. The time-dependent threshold and lawful common observation

The readout threshold must be formed at the OBSERVED time after
common base observation. This avoids silently replacing
`psi(v)-kappa(t'-s)` by `psi(v)-kappa(t-s)` inside a mixed pair.

More precisely first convolve the whole phase measure nu, the
original marked generator flux nu K, and the signed phase source
Q with the same base kernel. Disintegrate the observed marked flux
over observed nu to obtain its conditional row K_n. Because velocity
itself has not been smoothed, this row retains increment evenness
and the SAME full stable upper bound. The observed phase equation
still has streaming v and source Q_n. Then form BMC16--19 using
the single observed time t, row K_n, and that same observed phase
measure. All pair formulas now use one common velocity posterior.

These physical observed currents converge weakly to the actual
current BMC19. For the horizontal terms, integrate in a first; the
test becomes a bounded smooth function of t and psi(v), and local
|v| integrability pays transport. For the vertical term the same
threshold integration gives a bounded C2 velocity test, with the
uniform second-difference majorant min(|w|²,1). Dominated convergence
of the convolved marked flux proves the assertion. Signed sources
and true faces converge by the same bounded-test argument. Actual
source time, incoming velocity and mark can be kept jointly; the
observed-time error tends to zero in this joint representation.

This is a common PHASE observation followed by one deterministic
time-dependent readout. It is not an asymmetric history restriction
of only one endpoint of a smoothed current.

## BMC8. Whole horizontal mass, normality, and physical pushback

Let `h_a=(rho_a,j_a)` and

    N=[[P_psi,-m_psi],[-j,rho]].

At positive observation `DS h_a=diag(a,1)h_a+N h_a`.
For v>w, the symmetric pair contribution to N h_a is proportional to

    (v-w)(psi(v),-1)       when zeta(w)<a<zeta(v),
    (v-w)(psi(v)-psi(w),0) when a>zeta(v),
    0                     when a<zeta(w).

The straddling threshold length is at most psi(v)-psi(w), exactly.
Above both endpoints its length inside [-L,L] is at most 2L. Since
psi is bounded, integration in a gives

    int_(−L)^L |N h_a|da<=C_L COV.                    (BMC20)

The single terms use `a rho/J<=1` and
`int |v|nu/J<=C(rho+P_psi)/J<=C`. Hence

    int_(−L)^L |DS h_a/J|da<=C_L.                     (BMC21)

BMC18 gives the corresponding vertical base bound C_L rho/J.
Thus the ENTIRE pushed current has bounded base variation on each
compact threshold strip. Finite signed phase sources and true
cutoff/time faces pay its full normal boundary.

Normal-current compactness yields a limiting lift. The inverses are
uniformly Lipschitz, so their straight homotopy and local uniform
convergence give the genuine physical pushback of that limiting
lift to BMC19. This uses the full common-observation currents from
BMC7, not an assumed direct push of an unmollified arbitrary tag.

The compact entropy product rule is legal against this current:
its horizontal variation has a bounded base density and c_eta is
Lipschitz. At positive observation its WHOLE work is exactly

    grad c_eta dot Hhat_a
        =[G_eta rho_a+rho_eta j_a-j_eta rho_a]/J.      (BMC22)

Pass the product with the entire current and its boundary, as in
RCC/OCC; do not separate unpaired weak factors on the right.

## BMC9. Uniform short-slab chains at every stable order

Suppose c=1/h, the source bounds obey
`A_eta<=C_eta(1+c)` for each compact eta and for psi, and actual
linear source variation is at most C c rho on a retained relative
interior. Choose `A0>=2(1+A_psi+c)` with A0=O(c).
Then BMC15 is a UNIFORM Lipschitz bound, with no global V moment.

For a bounded normalized-time clamp Theta=vartheta(c[tau-s]),
the inverse first row in BMC11 gives

    |partial_1 Theta|<=c/a<=1,
    |partial_2 Theta|<=B c/a<=B.                      (BMC23)

The phase density rho/J and the rescaled density c rho/J are bounded.
The source and time-cutoff terms in a localized current are paid by
`c rho/J<=1`; the fixed chart/threshold terms use BMC21 and BMC18.
Thus the whole localized current AND boundary have uniform base
variation bounds. Uniform Lipschitz compactness now passes the
compact entropy potentials, normalized clock, their first Jacobians,
and the whole localized work exactly as in HST/NSC.

At FIXED h, with the actual finite velocity retained as a mark,

    Jac(tau,c_eta)=int eta(v)n_y(dv),
    partial_1 tau>=m,
    grad tau dot Hhat_a=int 1_(zeta(tau,v)<a)n_y(dv),  (BMC24)

where n is the limit of nu_n/J_n and m is its base mass. Across
varying h, identify the full rescaled base mass with a measure on
finite velocities only if the rescaled velocity marks are uniformly
tight. This condition is paid for the stated actual LMT/PCT/GSC
families with uniformly tight launch velocities: the original
conditional maximal estimate and the bounded distinguished source
preserve tightness. No finite moment is necessary for that assertion.

Without this extra tightness, retain instead q=psi(v) as a mark in
the COMPACT interval [-B,B], allowing mass at its two endpoints.
Write its limit as nhat_y(dq), with full base mass m. For compact
physical eta the function f_eta(q)=eta(tan(q)) extends continuously
by zero at those endpoints. The always-valid versions are

    Jac(tau,c_eta)=int f_eta(q)nhat_y(dq),
    partial_1 tau>=m,
    grad tau dot Hhat_a=int 1_(q-kappa(tau-s)<a)nhat_y(dq).

Rescaling tau gives the analogous normalized formulas and domination
of actual linear births by their rescaled active base measure. This
retains escaping velocity mass rather than losing it in a vague
finite-velocity limit. No limiting velocity graph is inferred. ASL/SLC
already show how a mixed velocity law and nonzero source work can
survive such a limit, even in their bounded-jump subcase.

## BMC10. Scope and provenance

This is an all-orders FULL-TAIL chart/current construction from the
stated actual law and bounded entropy-source assumptions. It avoids
the global first- and second-moment requirements of the raw hinge
chart by changing the chart, and avoids the infinite large-mark
hinge by using an explicitly shifted bounded readout. It keeps the
original row and signed phase source, rather than changing the law
to a bounded-jump process.

It does not prove a whole-graph selection for the unrestricted
problem, does not lift an arbitrary born-only physical history as a
positive normal subcurrent, and does not make the cumulative-source
work in BMC22 favorable. Critical-time/current-arc and receiving
entropy obligations remain. The new chart is not identified with
an old Minty chart by an unproved uniformly Lipschitz transition.

The bounded-monotone moment covariance and bounded-primitive
streaming mechanism have antecedents in PSH/MI/LVM. The specific
two-cumulative determinant, direct global inversion, compact-entropy
chain and bounded-readout positive threshold current are established
above. I also read in full PSC
`research/2026-11-02-window/direct_partial_spatial_chart_current.md`,
`ddaf3f6b138e1f3a59ef70a3fd73aac5aa059cdc`: it constructs an earlier
partial chart from ONE compact-velocity population and actual
separated cohorts, retaining its own singular-current gate. BMC
does not replace that stronger actual-cohort chronology by a generic
tag-lifting claim. RCC/OCC/HST/NSC supply the cited full-current
product and boundary procedures; BMC supplies their different
determinant and tail estimates explicitly.
