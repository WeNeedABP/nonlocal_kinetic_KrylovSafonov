# Gaussian heat geometry of the normalized regression pressure

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **HPG26**, version 2, frozen for independent audit.
Version 2 adds the complete MPE26 provenance check only; all formulas and claims of version 1 are unchanged.
Status: exact positive heat identity, transport sector, and a scoped
actual-law tail calibration. No pressure closure or target resolution.

This continues NVR with the SAME actual law and field. It identifies the
conditional velocity-weighted defect required by a Gaussian-noise argument.
An actual fixed-future spatial-reward example then shows why differentiating
that defect as an ordinary absolutely integrable moment hierarchy can demand
a moment the full native receiver does not have.

## 1. Same law and one additional Gaussian convolution

Keep NVR26's ordinary actual natural law, full Q, original birth fiber,
true eta reset, and bounded future harmonic U. Let the raw-X observation
kernel be

    K_(epsilon,h)=k_epsilon * gamma_h,       h>=0,

where k_epsilon is the same fixed Student kernel and gamma_h has covariance
h Id. The parameters epsilon>0, rho>0, zeta>0 are fixed. Differentiation
in h is ONLY an auxiliary observation-noise derivative. The actual physical
row and the future field do not change.

Write m,u,vbar,Sigma,c for NVR's conditional quantities for this ONE kernel.
Put

    A=1+rho,       eta_r=zeta/A,
    gamma=(Sigma+eta_r Id)^(-1)c=A b,
    a=u-gamma dot vbar,
    F=a(Y)+gamma(Y) dot V,
    e=U-F.

The symbol eta_r is a scalar regression ridge, not the eta receiver density.
Let R_(eta_r) be ordinary affine-V ridge risk,

    R_(eta_r)=inf E[(U-a(Y)-gamma(Y) dot V)^2
                                      +eta_r|gamma(Y)|^2].

Then the exact normalized-ridge value is

    BOX:
    P_(rho,zeta)=(rho/A) r_X+(1/A)R_(eta_r).               (HPG1)

This identity holds at positive zeta, not only formally at zero ridge.
It follows from (A Sigma+zeta Id)^(-1)
=A^(-1)(Sigma+eta_r Id)^(-1).

## 2. Exact positive Gaussian heat derivative

Define the (d+1)-feature vector psi=(1,V), the moment matrix and numerator

    M=E[K psi tensor psi]+eta_r m diag(0,Id),
    N=E[K U psi],
    alpha=(a,gamma)=M^(-1)N.

Both M and N obey the same output heat equation with coefficient 1/2.
The optimized risk is E U^2-int N^T M^(-1)N. Integration by parts gives

    partial_h R_(eta_r)
       =sum_j int (partial_j alpha)^T M(partial_j alpha)
       =int m E_y|grad_y F|^2
                           +eta_r int m|grad_y gamma|^2.  (HPG2)

For example, differentiating the observed quadratic term gives
int alpha dot Delta N-(1/2)alpha^T(Delta M)alpha.
The derivative-of-M cross terms cancel after one integration by parts,
leaving minus the displayed matrix square. This fixes the heat factor.

Since E_y(V-vbar)=0,

    E_y|grad F|^2
       =|grad u-(grad vbar)^T gamma|^2
            +sum_j (partial_j gamma)^T Sigma(partial_j gamma).

Consequently

    BOX:
    partial_h P_(rho,zeta)=F_(rho,zeta)>=0,

    F_(rho,zeta)
      =(rho/A)int m|grad u|^2
        +(1/A)int m[
           |grad u-(grad vbar)^T gamma|^2
             +sum_j(partial_j gamma)^T
                       (Sigma+eta_r Id)(partial_j gamma)]. (HPG3)

The formula uses only the second moment at fixed positive ridge and
fixed positive Student width. Positive h may be used first, then
decreased to zero. The Student convolution and the NVR score bounds
justify localization; no derivative of q or instantaneous source energy
is introduced.

## 3. Exact transport sector and its actual pressure defect

The affine normal equations are

    E_y e=0,       E_y[e(V-vbar)]=eta_r gamma.

The optimizer envelope, including the transport of the ridge base mass,
therefore gives

    T_affine=2 E[e(V-vbar) dot grad_y F],                 (HPG4)

for the reverse physical transport current. To verify the cancellation,
start with 2E[e V dot grad F] and subtract the ridge-base transport
2eta_r int m vbar_j gamma_i partial_j gamma_i.
The normal equations make their velocity-mean parts identical.

For raw position risk, T_X=2E[(U-u)(V-vbar) dot grad u].
Combine these formulas through HPG1. Define the NONNEGATIVE actual
conditional-pressure defect

    M_(rho,zeta)
       =(rho/A)E[(U-u)^2|V-vbar|^2]
             +(1/A)E[e^2|V-vbar|^2].                    (HPG5)

If this quantity is finite, weighted Cauchy--Schwarz across the two
terms gives the exact useful sector

    BOX:
    |T_(rho,zeta)|<=2 sqrt(M_(rho,zeta) F_(rho,zeta))
                    <=lambda_0 F_(rho,zeta)
                          +lambda_0^(-1)M_(rho,zeta)     (HPG6)

for every lambda_0>0. The second factor in the first Cauchy--Schwarz
step omits only the nonnegative ridge-gradient term from HPG3.

This identifies the required quantity; it does NOT prove M<=C P.
In particular a positive growth of Gaussian variance adds
+ h'(t) F to a risk derivative. One cannot treat that term as negative
diffusion without specifying the actual sign of the chosen noise path.

NVR's signed physical transport needs only a third velocity moment.
HPG5 can need a FOURTH moment because e contains gamma dot V.
A sufficient native regime for HPG5--6 is

    d+2sigma>4.                                          (HPG7)

BCV's strict moment range then supplies a moment above four. This
stronger restriction is not suppressed.

## 4. Same-prior native transfer of the pressure norm

At a fixed actual prior, HPG5 is a positive quadratic form in the label:
conditional centering and the ridge projection are linear. Let F_1,F_2
be two bounded labels in [0,1], let d_0=E|F_1-F_2|<=1, and suppose
E|V|^p<=C for some p>4. Uniformly in the spatial noise scales,

    |sqrt(M(F_1))-sqrt(M(F_2))|
        <=C_(rho,p)(1+eta_r^(-1/2))
                         d_0^((1-4/p)/2).               (HPG8)

Here is the direct estimate. On a posterior fiber put
d_y=E_y|F_1-F_2| and Delta=F_1-F_2. The difference of ridge slopes obeys

    |gamma_Delta|<=C eta_r^(-1/2)sqrt(d_y).

The centered label error costs
E[|Delta|^2|V-vbar|^2] and d_y E_y|V-vbar|^2.
The slope term costs

    C eta_r^(-1) int m d_y E_y|V-vbar|^4.

Holder, conditional Jensen and d_y<=1 bound the last expression by
C eta_r^(-1)d_0^(1-4/p). The two quadratic-velocity terms have the
stronger exponent 1-2/p. Applying the triangle inequality for the
seminorm sqrt(M) proves HPG8.

This is a SAME-prior transfer. Applying it to the actual U and immutable I
uses their genuine fidelity and moment bound. It does not replace the
ordinary prior by its product receiver. At a true product birth, for I,

    gamma_I=0,
    M_(rho,zeta)(I)=r_X(I) int |v|^2 eta(v)dv.             (HPG9)

The pressure defect initially has a structural linear risk bound.
No theorem here propagates that bound through the original feedback.

PWW additionally pays polynomial weights on actual physical jump work.
For example its k=2 estimate pays the uncentered sender/receiver
quadratic-velocity factors multiplying |Delta U|^2. It does not by itself
control arbitrary posterior-dependent coefficients or provide a fifth
velocity moment. Thus it cannot alone close a differentiated HPG5
hierarchy.

## 5. A full-row fixed-gap calibration for the fifth transport flux

This subsection changes the observation to WRAPPED raw X on a fixed
period. It is an explicit actual-law calibration for a proposed moment
hierarchy, not a counterexample to NVR's unwrapped theorem or to the
authoritative Holder target.

Fix d=1 and 3/2<sigma<2. Take q identically one and

    g(v)=c<v>^(-1-sigma),       eta=Z^(-1)g^2.

The natural velocity process is reversible with invariant eta:
eta(v)Q(v,u-v) is a symmetric multiple of
g(v)g(u)|u-v|^(-1-sigma). It contains the same genuine constant-rate
eta reset, and every original stable mark remains.

Let X_0 be Haar on one compact interval of period L=1, independently
of V_0~eta. Evolve REAL X by X_t=X_0+int_0^t V_s ds. No physical
position quotient or velocity cutoff is made. Because this row is
independent of X, conditional on the ENTIRE velocity path the variable
X_t modulo one remains Haar. Hence, at every physical time,

    (X_t modulo one) is independent of the whole V path,
    V_t has exactly the eta law.                         (HPG10)

Observe (X_t+independent Student-plus-Gaussian noise) modulo one.
Its output density is Haar and its conditional velocity law is eta.

Put k=2pi and A_Delta=int_0^Delta V_s ds under stationary eta.
Strong L2 continuity gives A_Delta/Delta -> V_0 in L2 as Delta->0.
Since sin(k A_Delta)/Delta -> k V_0 in L2 as well,

    B_Delta=E_eta[V_0 sin(k A_Delta)],
    B_Delta/Delta -> k E_eta V_0^2>0.                    (HPG11)

One justification of the L2 step is
E(V_s-V_0)^2=2[||V||_2^2-<V,P_sV>] ->0.
Reversibility supplies a strongly continuous self-adjoint Markov
semigroup here; only the displayed L2 continuity and stationarity
are needed for the small-Delta conclusion. Uniform integrability of
(A_Delta/Delta)^2 and boundedness of sin z/z justify its sine version.

Choose Delta_0>0 sufficiently small ONCE so B_Delta>0 for
Delta in [Delta_0,2Delta_0]. This gap remains fixed as the amplitude
below tends to zero. Set T=4Delta_0 and use the actual positive-age
strip J=[2Delta_0,3Delta_0].

For a_n down to zero and fixed 0<c_0<1/2, use the genuine future
SPATIAL terminal reward

    Y_n=a_n[1/2+c_0 sin(k X_T)],
    U_n(t,x,v)=E_(t,x,v)Y_n,       I=0.                  (HPG12)

This is the same smooth bounded actual backward harmonic field on J.
It has a fixed positive reward gap and lies in [0,a_n]. Thus ordinary
and literal product receiving fidelity are O(a_n), and its full ordinary
and every fixed polynomial-count-weighted future bracket are O(a_n^2).
For the latter, scale the fixed bounded martingale by a_n and use its
finite bracket/count moments. The true source and all full tails are
unchanged. This is a ONE-color calibration; a nondegenerate two-color
coarse face is absent.

Let Khat(k)>0 be the Fourier coefficient of the wrapped observation
kernel. Positivity follows from the Gaussian-mixture representation
of the Student kernel and the Gaussian factor. Symmetry of the
velocity path gives E_eta[V exp(i k A_Delta)]=i B_Delta.
Consequently the exact conditional covariance is

    c_V(t,y)
       =a_n c_0 Khat(k) B_(T-t) cos(k y).                (HPG13)

The conditional mean velocity is zero and its variance is the fixed
positive s_eta=E_eta V^2. Hence the ordinary affine-ridge slope in HPG1 is

    gamma_n(t,y)=c_V(t,y)/(s_eta+eta_r).                  (HPG14)

It is nonzero on an open set of outputs throughout J. There the residual
e_n=U_n-u_n-gamma_n V has |e_n|>=|gamma_n||V|/2 at all sufficiently
large |V|, since U_n-u_n is bounded.

The eta tail has finite p-moment exactly for p<1+2sigma. Therefore its
fourth moment is finite, whereas its absolute fifth moment is infinite.
The pressure defect HPG5 is finite, but the direct latent-moment
transport flux needed to differentiate its affine component satisfies

    E_y[ |V| e_n^2 |V-vbar|^2 ]
         >=c |gamma_n(t,y)|^2
                    int_(|v| large)|v|^5 eta(v)dv
         =infinity                                      (HPG15)

on that open output set. This holds for every a_n>0, however small its
actual fidelity and work budgets are.

## 6. Exact meaning of the calibration

HPG15 rules out assuming absolute integrability of the fifth-moment
transport flux in an otherwise routine pressure-defect hierarchy.
It uses a true positive-age law, a fixed future spatial reward, a true
full product receiver, and all original physical marks. It is not an
arbitrary snapshot.

The leading fifth-degree term is odd for this symmetric calibration,
so a symmetric cutoff can cancel it. No statement here rules out such
a renormalized signed hierarchy, a bounded-velocity feature construction,
or a different pressure functional. Nor does divergence of this auxiliary
absolute flux imply a failure of classical solution regularity.

The distinction between wrapped and unwrapped raw-X observation is
essential: HPG10 is the exact wrapped-Haar mechanism. The calibration
has not been transferred to an unwrapped conditional law by ignoring
its physical displacement.

The remaining positive target-facing obligation is to control the
actual defect HPG5, or its full signed transport contribution, through
the native chronology while retaining legal noise derivatives. Ordinary
moments, PWW weighted work, and the exact birth identity HPG9 do not
supply that propagation by themselves.

## 7. Sources and provenance

- NVR26 v1, blob 9076534d2c74641282dcd294fae3d4d1a6f0c625:
  normalized regression, full collision sector, exact transport, and
  positive-ridge scope. Its scalar formulas were co-discussed with root.
- BCV26 v2, 8be4e3e3899e49b9e9d41c6d86144feef922d328:
  full natural moments and the actual fixed-ridge affine calculation.
- PWW26 v2, 3af1816ad5c4deb455622d7767859a31d438b14e:
  actual polynomial sender/receiver bracket weights, with its exact
  strict moment range and distinct fresh-source limitation.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  actual smooth backward field, birth bit, full row, and true reset.
- RSO26 v1, 30a26c3672c65b569434d2a4b8c6d0b2179c816a:
  earlier actual real-line wrapped-Haar construction and reversible
  eta law. HPG uses that same lawful mechanism with a fixed future
  spatial payoff, not a stationary full kinetic law on the real line.

The matrix heat identity is the standard perspective-square identity.
The scoped additions are its exact positive-ridge decomposition in NVR,
the pressure norm transfer, and the fixed-gap full-tail calibration.
Independent audit is requested; no target closure is claimed.

Fixed project deadline: 2026-11-17 05:39:07 UTC.

## Provenance addition in version 2

The full inherited note `research/2026-10-29-window/root_matrix_pressure_entropy.md`
(blob `2cfd792ddee298a6fb368978e95f2f5f427ad6a4`) was read after the
independent v1 audit. MPE3--5 already establish a positive Gaussian heat
dissipation for an uncolored determinant-pressure entropy and explicitly
retain both the inverse-pressure fourth-moment gate and the unfavorable
increasing-noise direction for an unsmoothed conclusion. Those broad ideas
are inherited, not new here. MPE's actual-law scope uses a truncated
velocity martingale and localized positive covariance; HPG instead keeps
the full natural row and the same native harmonic label, uses positive-ridge
affine projection without a pressure floor, derives HPG8's same-prior
label transfer, and gives HPG10--15's actual fixed-gap wrapped-X fifth-flux
calibration. These are the distinct scoped additions. MPE does not supply
the unresolved linear pressure-risk estimate in HPG, and HPG does not
supply MPE's missing inverse-pressure source budget.
