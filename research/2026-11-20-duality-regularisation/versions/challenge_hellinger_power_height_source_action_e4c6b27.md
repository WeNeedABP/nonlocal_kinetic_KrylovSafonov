# Hellinger overlap of power heights: source completion and native history

Date: 20 November 2026. Author: `/root/native_challenge`.
Status: written auxiliary theorem and conditional native application.
Independent review requested. No complete coarse communication gate or
unrestricted Hölder theorem is asserted.

## 1. Question and exact dependencies

The power-height result `duality_power_height_native_entropy.md`, exact
blob `13e674b5622671006d849520c148cfacbeca39c2`, separates the feature
power p from the overlap exponent k. The present note treats the
normalized k=0 endpoint: Hellinger overlap. It avoids a coarse overlap
normalization of order `2^(-1/k)`, at the price of genuinely unbounded
first variations and the stricter history condition p>2.

The finite frame theorem `root_convex_height_observer_and_finite_frame.md`
at `ed9a28cceb10c0c65171f68427f377a52c65ff9e`, the incoming heat theorem
`root_incoming_heat_paid_by_native_history.md` at
`f5e70eacb0e35dbe14d1f4c0bad4adc738c002aa`, and the original matrix action
`9f6b30714c5459e2fba91c0d312930702b77895d` were read. The native heights,
their actual original law, source inequality, full receiving tails,
true exits, sharp modulus and ordered limits are the explicit inputs
PH18--24 of the first note; they are not constructed afresh here.

All differential calculations below can first be made with finite
bounded heights, positive Gaussian-smoothed populations, finite marks,
and compact source localization. Unbounded-height or all-mark use
requires the stated integrability or a justified localized limit.

## 2. The overlap and observed height convexity

Put

    F(u)=u^(-p),       u>=1,       p>0,
    Phi(a0,a1)=sqrt(a0 a1),
    T0=(1/2)sqrt(a1/a0),   T1=(1/2)sqrt(a0/a1).        (HH1)

The identity `sum_i a_i T_i=Phi` is exact. No bound on T_i alone is
claimed. For a fixed common probability observation K and fixed finite
latent measures mu_i, set `a_i=K[F(u_i)mu_i]`, `E=int Phi(a0,a1)`.

Along any height segment, weighted Cauchy--Schwarz gives

    (a_i')^2/a_i <= [p/(p+1)] a_i''.

The exact Hessian is

    Phi_ij=T_i T_j/Phi-delta_ij T_i/a_i.

Consequently

    E'' >= (1/(p+1)) sum_i int T_i K[F''(u_i)(u_i')^2 mu_i]
                  +int (sum_i T_i a_i')^2/Phi >=0.    (HH2)

Thus the COMPLETE observed Hellinger functional is jointly convex in
the native heights, with a strict latent source fraction 1/(p+1).
Both posterior variations are retained.

The fixed-frame supporting inequality and finite changing-frame
inequality of the root note follow verbatim from HH2 and common-channel
data processing. For Gaussian heat matrices C and C+B, the exact old
feature debit is

    E_(C+B)-E_C=int_0^1 I_(C+sB;B) ds >=0,             (HH3)

where, for `a=a0+a1`, `beta=a1/a`, and `r=beta(1-beta)`,

    I_(C;B)=int [a/(4r^(3/2))] grad beta^T B grad beta.

Actual Gaussian covariance is 2C. This fixes the heat normalization.

## 3. The unbounded posterior weight still has a Gaussian risk-log bound

For the same independent common Gaussian observation, let
`D=L^T grad`, `Xi=-(1/2)L^T C^(-1)N`, and
`kappa=||L^T(2C)^(-1)L||`. Write

    s_i=E[Xi | Y,i],    Delta=s_1-s_0,
    e(y)=sqrt(a0(y)a1(y)),   E=int e,
    I=int e |Delta|^2/4.                                (HH4)

The last equality is the Fisher formula in HH3 for B=LL^T, since
`D beta=r Delta`. Let M_i be the masses of the two coloured latent
measures and `M=M0+M1`. A zero-mass population is handled by a limit.

For each colour i and t>=0 let
`P_i(y,t)=P(|Xi|^2>t | Y=y,i)`. By Cauchy--Schwarz,

    int e P_i <=sqrt[M_(1-i) int a_i P_i^2]
               <=sqrt[M0 M1 P_i(|Xi|^2>t)]
               <=C sqrt(M0 M1) exp(-c t/kappa).         (HH5)

It is also at most E. The unconditional Xi under each coloured latent
law is the same centred Gaussian, independently of the latent prior;
this is the only Gaussian-independence assertion used. Integrating
the minimum of these two bounds in t proves

    int e E[|Xi|^2 | Y,i]
               <=C_d kappa E log(eM/E).                (HH6)

Here `E<=sqrt(M0 M1)<=M/2`, and constants absorb the harmless tail
normalization. Since `|Delta|^2<=2(E_0|Xi|^2+E_1|Xi|^2)`,

    I <=C_d kappa E log(eM/E).                          (HH7)

Unlike the bounded-k proof, no bounded-U posterior assumption is used.
This is a Hellinger-tail estimate with an explicit Cauchy--Schwarz
payment. It remains valid for arbitrary finite latent priors.

The one-mark incoming heat theorem therefore extends to Hellinger.
With the exact original dilation marginal, its same c_dom and b range,

    Delta_heat <=C_d b/c_dom int_0^1 Q kappa_s
                            E_old,s log(eM/E_old,s) ds. (HH8)

Monotonicity, degree-one homogeneity and data processing used in that
proof all hold for Hellinger. E_old,s is still the literal frozen
pre-height feature under the actual original bridge and mirror frame.

## 4. Exact matrix and source completion on an actual height bridge

Consider the actual arithmetic-height bridge
`U_i(s)=E[u_i,post | original current Stein information]`.
Let Q>0 be its genuine variance parameter and A its original bounded
positive matrix: `lambda I<=A<=Lambda I`. The exact semimartingale
source `duality_actual_semimartingale_height_bridge.md`, blob
`9bfb5918afe47d56e99dd4c26581d91708f5ecf4`, M2--M5, supplies a
predictable vector eta_i with `d<U_i,W>=Q A eta_i ds`. It requires
no Markovness or differentiability of U_i as a function of the current
state. Any orthogonal continuous bracket or revelation jumps create
additional NONNEGATIVE scalar convexity source.

The actual initial filtration germ need not be trivial. As in M2a,
start the observed height at the deterministic conditional endpoint mean
m_i at time 0-minus, then add the possible hidden disclosure
`m_i -> U_i,0`. Its curvature `D_F(U_i,0,m_i)>=0` is included in the
bridge birth. Its output increment is positive because W_0=0 and the
Gaussian channel is unchanged. Thus the total expected curvature is
`E F(U_i,1)-F(m_i)`, including the initial germ; the singular-source
secant rule below applies to this initial atom too. No zero-one law
for the SDR initial germ is assumed.

For the absolutely continuous part of that weak product rule,

    dot a_i=(Q/2)D_j D_l(m_i)_(jl)-div_D J_i+B_i,
    m_i=a_i A_i,
    J_i=observation[Q p_i F'(U_i) A eta_i],
    B_i>=observation[(Q/2)p_i F''(U_i)|eta_i|_A^2].      (HH9)

In a smooth Markov case eta_i=grad U_i and equality holds for the
displayed current-generated birth. In general p_i denotes the actual
latent measure in this notation; the weak measure formula M10 is the
precise interpretation.

The Gaussian is independent of the complete latent bridge point.
Set `b_i=J_i/a_i`, `d_i=B_i/a_i`, and `c_p=p/(p+1)`.
Conditional matrix Cauchy--Schwarz gives the SHARP structural relation

    b_i^T A_i^(-1)b_i <=2 Q c_p d_i.                  (HH10)

To verify it, use the feature-weighted conditional law with density
proportional to `p_i F(U_i)` and apply matrix Cauchy--Schwarz to
`Q E[(F'/F)A eta_i]`. The remaining square is
`Q^2 E[(F'/F)^2|eta_i|_A^2]`, and
`F'^2/(F F'')=c_p`. No upper ellipticity factor is lost in HH10.

Let `Abar=(A0+A1)/2` and

    R=Cov(A,Xi | Y,1)-Cov(A,Xi | Y,0)
                          +(A1-A0)(s1+s0)/2.

One integration by parts in the exact matrix action gives

    dot E_matrix=(Q/8)int e [Delta^T Abar Delta+R dot Delta]. (HH11)

Indeed `div_D m_i=a_i E[A Xi | Y,i]`, and
`D T0=T0 Delta/2`, `D T1=-T1 Delta/2`. Expanding
`A1 s1-A0 s0=Abar Delta+(A1-A0)(s1+s0)/2` gives HH11.

The current and nonnegative birth contributions are exactly

    dot E_current+source
       =int e Delta dot (b0-b1)/4 + int e(d0+d1)/2.

Write the genuine OBSERVED source as

    S=int (T0 B0+T1 B1)=int e(d0+d1)/2 >=0.

Choose `eta=1/[2(p+1)]`. Completing the two matrix squares using
HH10 pays the current by only `(1-eta)S` and leaves

    dot E_matrix+current+source
      >= [Q/(8(2p+1))]int e Delta^T Abar Delta
                 +(Q/8)int e R dot Delta +eta S.      (HH12)

For clarity, the adverse square from colour i is
`-Q c_p e Delta^T A_i Delta/[16(1-eta)]`; summing it and
using `1-c_p/(1-eta)=1/(2p+1)` proves the coefficient in HH12.

The conditional covariance definition implies

    |R|^2 <=C Lambda^2 sum_i E[|Xi|^2 | Y,i].

Combining HH6 with Young's inequality in HH12 gives

    dot E >= [lambda Q/(4(2p+1))] I +eta S
              -C_(d,p)(Lambda^2/lambda)
                         Q kappa E log(eM/E).          (HH13)

This retains the ACTUAL weighted source, not its unweighted total mass.
If the independent Gaussian heat matrix decreases at rate
`-bQ LL^T`, its exact antiheat contribution is `-bQ I`. Therefore
for `b<=lambda/[8(2p+1)]`,

    dot E >= [lambda Q/(8(2p+1))] I +eta S
              -C_(d,p)(Lambda^2/lambda)
                         Q kappa E log(eM/E).          (HH14)

The bridge Fisher, source and score debit all belong to the SAME
actual height bridge and current Gaussian frame. The formula permits
arbitrary original latent matrix labels. It does not claim that their
score debit is a strict fraction of the favorable Fisher/source.

HH14 applies as a measure inequality on the actual bounded-height
bridge: retain the absolutely continuous S above and, for singular
source, its exact nonnegative entropy increment from M11. At a source
jump this is the integral of the varying first variation along the
positive output-density increment; it is not the old first variation
times that increment. Retaining eta times that singular increment is
valid because its full contribution is nonnegative and eta<1.

For the intended bounded-height COMMON-carrier application, both
features lie between one fixed positive constant and one, so their
output densities have a bounded ratio. The BV-chain first variations
are then bounded and the cited M10--M11 argument applies directly.
With different unweighted carriers, bounded endpoint heights alone
do not bound T_i globally; use the earlier stated localized
integrability hypotheses instead. Removal of the common-carrier cap
must keep the actual source secants and the signed physical pairing.

## 5. A full-jump log-odds reserve before observation

The scalar source minimization PH4 also has a clean Hellinger form.
For positive population densities a_i at z,z', write

    ell(z)=log(a1(z)/a0(z)),   Delta_ell=ell(z')-ell(z).

Multiply PH4 by each original unweighted source density and sum. With
the Hellinger first variations in HH1, the lower reserve is exactly

    (p+1)Phi(a0(z),a1(z))
             [cosh(Delta_ell/(2(p+1)))-1]
       >=Phi(a0(z),a1(z)) Delta_ell^2/[8(p+1)].        (HH15)

The identity follows from `a_i T_i=Phi/2` and
`T0(z')/T0(z)=exp(Delta_ell/2)`, with the opposite ratio for colour 1.
It may be integrated against a nonnegative original rate shared by
both colours at the SAME source. It does not apply directly to two
different output-conditional rows after observation. Zero populations
require positive approximation, not substitution into log odds.

## 6. Native classifier and summability for p>2

For the FROZEN pre-height population, assume exactly the original-law
sharp-modulus, lower-height barriers, finite native scale window and
mirror-noise hypotheses PH21--24 in the power-height source.

For the ACTUAL arithmetic-height bridge, use instead the full endpoint
classifier in `duality_height_bridge_endpoint_classifier.md`, exact
blob `3a8436597b34cf9fcb7d5f9f0f3dd2e298701c33`, E2--E5.
Its conditional Jensen inequality gives, output by output,
`a_i<=a_i^end`, where the right side weights the actual original
post-current receiver by F(u_i,post). Hellinger is coordinatewise
increasing, so this domination passes to its overlap. The classifier
is then applied to those endpoint-weighted populations, using the
endpoint-to-output noise identity E7 and its full-tail bounds E10--11.
No pre-height freezing or endpoint source compensation is inserted.

In either declared case, the corresponding classifier error L(z) is
bounded by

    L(z)<=C M[(1+c tau z)^(-p)+exp(-d z)].              (HH16)

For the actual-bridge case the fixed enlarged-box receiving-tail term
is included in the exponential term, exactly as in E15; its margin
remains in C.

For ANY two output densities and ANY binary classifier, split output
space into the two decision sets and apply Cauchy--Schwarz there:

    int sqrt(a0 a1)<=sqrt[M L].                        (HH17)

Thus, after also averaging on the same normalized mirror and original
time/birth carriers,

    E(z)<=C Mbar[(1+c tau z)^(-p/2)+exp(-d z/2)].       (HH18)

Perspective concavity of `E log(eM/E)` gives the corresponding bound
with one logarithm. Its z integral is finite for p>2. Consequently
the full mirror risk-log history is bounded independently of the fine
logarithmic width in the declared finite native window. The exact
outside `1/(b r)` carrier and all tau dependence remain. The fixed-alpha
feature floor still prevents taking r to zero before the native limit.

For a common observed density component with masses m0,m1,
`a_i>=m_i k` and `int k=1`, the coarse lower bound is simply

    E>=sqrt(m0 m1).                                    (HH19)

There is no small `2^(-1/k)` normalization factor. This improves that
particular parameter bookkeeping; it does not guarantee that the actual
common masses dominate HH18's history budget.

## 7. The native signed source and the real remaining obligations

If `u_i=1+tau H_i` and the ACTUAL original height inequality is
`(P+L)H_i<=A`, its tested negative drift is controlled by homogeneity:

    sum_i int F'(u_i) tau A K^*T_i dmu_i
           >=-p tau A sum_i int F(u_i) K^*T_i dmu_i
           =-p tau A E.                               (HH20)

This controls the displayed product despite unbounded T_i. It is NOT
a claim that K^*T_i is uniformly bounded, nor an absolute integrability
bound on an unpaired signed height generator. The physical/mark
cancellation must first be made under finite original localization.
All favorable source and true exit terms must be retained in its limit.

The present note supplies: joint observed-height convexity, a Gaussian
history bound without bounded posterior tests, an exact all-contrast
matrix/current/source completion, and a native p>2 history criterion.
The next missing steps are still (i) the complete original compensated
height rectangle with its unbounded first variations, (ii) the genuine
fine and true physical/exterior faces in the correct limit order, and
(iii) a strict comparison with the SAME actual coarse common component.
