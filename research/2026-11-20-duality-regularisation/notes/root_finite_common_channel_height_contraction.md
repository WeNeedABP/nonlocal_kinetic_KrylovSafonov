# A finite common jump retains the full height Bregman remainder

Date: 20 November 2026. Author: `/root`.
Identifier: **FCH34**, version 2. The exact first version is preserved
as `versions/root_finite_common_channel_height_contraction_09286ea.md`,
blob **09286ea592ddafa6741d80ada124495dfb4cdc78**. This version uses the
reviewer's simpler small-mark squeeze and clarifies the constant-height
check; the finite common-channel inequality is unchanged.
Status: complete finite common-channel theorem and exact positive
remainder; independent written audit requested. Its proposed revealed
Gaussian-clock rectangle is stated with the precise construction below.
No operational-history absorption or unrestricted target resolution is
claimed.

## 1. The finite jump, not its infinitesimal population tangent

Let mu be a finite positive incoming measure on phase space. Let
K_C(y-z) be a common Gaussian observation kernel of covariance 2C>0.
Fix positive bounded height fields 1<=u_i<=U, i=0,1, and p>0. Write

    F(u)=u^(-p), eta=1/(p+1),
    n_i(u;y)=int K_C(y-z) F(u_i(z))mu(dz),
    J_C(u)=int sqrt(n_0(u;y)n_1(u;y))dy.               (FCH1)

Let G be ANY translation probability channel, with increments Dw for
a fixed linear map D. It is independent of the incoming state and is
common to both fields. Gaussianity and symmetry are unnecessary for
the theorem in this section. Define the actual pushed populations

    n_i^+(y)=int mu(dz) int G(dw)
                F(u_i(z+Dw))K_C(y-z-Dw),
    E^+=int sqrt(n_0^+ n_1^+)dy,
    m_i(z)=int G(dw)u_i(z+Dw).                         (FCH2)

Then

    E^+ >= J_C(m).                                    (FCH3)

The heights in m are the true receiving heights. No receiver value,
incoming parent, or observation noise label is replaced.

### Proof

Let T_i^+(y)=(1/2)sqrt(n_(1-i)^+(y)/n_i^+(y)) be the ACTUAL
post-jump optimal Hellinger tests. They satisfy T_0^+T_1^+=1/4 and
are bounded above and below by the common-carrier cap. Pulling the
post-jump observation back by the same w gives exactly

    E^+=sum_i int mu(dz) int K_C(y-z)dy
                   int G(dw)F(u_i(z+Dw))T_i^+(y+Dw). (FCH4)

For each fixed i,z,y, Hoelder with exponents p+1 and (p+1)/p gives

    P_G[(T_i^+)^eta](y)
      <=[P_G(F(u_i)T_i^+)](z,y)^eta m_i(z)^(1-eta).

Consequently the last integral in FCH4 is at least

    F(m_i(z)) S_i(y),
    S_i(y)=[P_G((T_i^+)^eta)(y)]^(1/eta).              (FCH5)

The same common shift in both tests is crucial. Cauchy--Schwarz gives

    P_G((T_0^+)^eta) P_G((T_1^+)^eta)
       >=[P_G((T_0^+T_1^+)^(eta/2))]^2=4^(-eta).

Thus S_0S_1>=1/4. For every pair of nonnegative a_0,a_1, this implies
S_0 a_0+S_1 a_1>=sqrt(a_0a_1). Integrating FCH5 against the ORIGINAL
incoming Gaussian observation therefore proves FCH3.

The proof uses translation covariance of the same observation and
the state-independent common channel. It does not apply to an
arbitrary state-dependent residual row by changing its name to G.
It also does not identify an operational bridge posterior with either
the incoming or post-jump posterior.

## 2. The exact full source-subtracted finite action

The functional J_C is convex in the two positive height fields. For
example, u->u^(-p) is log-convex; integration preserves log-convexity,
as do the product and square root in FCH1. Integrating the resulting
pointwise convex functions proves convexity of J_C. This agrees with
the stronger quantitative height convexity already checked in the
window's Hellinger source notes.

Let T_i^0 be the actual pre-jump tests and put

    D_G=DJ_C(u)[m-u]
       =sum_i int mu(dz) F'(u_i(z))(m_i(z)-u_i(z))
                                      (K_C^*T_i^0)(z),
    B_G=J_C(m)-J_C(u)-D_G>=0,
    C_G=E^+-J_C(m)>=0.                                (FCH6)

There is the EXACT equality

    E^+-E^0-D_G=B_G+C_G>=0.                           (FCH7)

In particular the whole finite jump retains the full base-frame
height Bregman remainder. There is no observer-frame debit when C
excludes this common physical mark. There is no negative finite-rate
residual loss, and no requirement p<=1.

This differs from ULR34/LHG34. Their X_G is the pre-test pairing with
an infinitesimal population change, while E^+-E^0 here is the genuine
finite entropy jump conditional on its clock mark. Concavity normally
places the latter below the former. FCH3 proves its lower bound by
using the true receiving heights and the induced power-mean tests;
it does not reverse the generic concavity inequality.

## 3. Two explicit nonnegative pieces of the finite channel gap

The proof has not merely thrown away a sign. Define

    A_i(y)=P_G((T_i^+)^eta)(y),
    theta_i(y,w)=(T_i^+(y+Dw))^eta/A_i(y),
    r_i(z,y,w)=u_i(z+Dw)/(m_i(z)theta_i(y,w)),
    Psi_p(r)=r^(-p)+p r-(p+1)>=0.                    (FCH8)

Here theta_i is a probability density relative to the ORIGINAL G
and int theta_i r_i dG=1. The exact weighted Hoelder deficit is

    P_G[F(u_i(z+Dw))T_i^+(y+Dw)]-F(m_i(z))S_i(y)
       =F(m_i(z))S_i(y) int theta_i Psi_p(r_i)dG.      (FCH9)

The remaining test-product deficit is

    D_test(y)=sum_i n_i(m;y) S_i(y)
                           -sqrt(n_0(m;y)n_1(m;y))>=0. (FCH10)

Consequently C_G is EXACTLY the integral of FCH9 over its original
mu(dz)K_C(y-z)dy, summed over i, plus int D_test(y)dy. Each term
retains the true post-output test, incoming parent, actual receiver
and common mark. This is a finite-source allocation, not a second
copy of the infinitesimal Renyi/height-gap action.

For globally constant heights and the present common incoming mu,
both feature populations are proportional and B_G=C_G=0, as expected.
The same proof also applies to two distinct incoming measures whenever
the displayed tests are integrable (or after a compatible truncation).
In that extension, constant heights make C_G the ordinary common-
convolution Hellinger gain. The common-mu theorem is the one used in
the native rectangle; no distinct-cohort extension is needed there.

## 4. Application to the unchanged original Gaussian branch

The inherited common-branch marking is CGB,
`research/2026-11-01-window/direct_common_gaussian_branch.md`, exact
blob **80fab081b5b381c45b4f965b603d7c10566df99d**, read completely.
The present window's AGR34 half-floor refinement preserves the
residual row's strictly positive bounded even Gaussian tilt. Its
first exact version is **ab02305b2aeab71aa59700ce6caee519ec0631a6**;
the provenance-only second version is
**2f6c7cf158c8ef487c5916c404a10a77cb33c452**. Its unchanged endpoint
law is

    P_(z,Q)=c G_Q+(1-c)R_(z,Q),
    G_Q=N(0,c_-Q I),       0<c<=1/2.                  (FCH11)

Append its branch label on the original actual endpoint as in AGR.
Now reveal BOTH branch Q clocks, but neither branch's endpoints.
Use ONLY the residual Q clock for the independent Gaussian observer
C=b Sigma^R_(t,r). This is a new conditional entropy experiment;
the previously computed averaged AGR entropy is not relabeled.

The deterministic joint marked compensator in AGR identifies two
independent exogenous clocks, and conditional Gaussian endpoint marks
with their common rows. Conditioning their complete Q skeletons
therefore leaves the Gaussian endpoint at each of its atoms common
and independent of the earlier physical path. The residual endpoint
row remains its actual predictable R row. Dependence of later
residual endpoints on earlier Gaussian endpoints is fully retained.

At a Gaussian-branch atom there is no observer jump, because its Q
does not enter Sigma^R. FCH7 applies to the actual finite conditional
population transition at that atom. At a residual atom use the actual
residual bridge, full entrance, positive source/Fisher and distinct
incoming heat from AGR. No Gaussian-branch bridge or auxiliary heat
copy is added.

After averaging the two exogenous clocks by their original Palm
identities, their signed height means are exactly

    c int nu_a(dQ)(G_Q u-u)
       +(1-c)int nu_a(dQ)(R_(z,Q)u-u)=L_original u.    (FCH12)

The base tests are those of this new clock-conditioned experiment.
The incoming carrier does not depend on future Gaussian Q marks,
and its observer does not use them, so insertion of a Gaussian mark
at the current physical time does not alter its pre-test. As in the
original residual rectangle, a residual insertion uses the base frame
before adding its own mirror copy. These are the two precise Palm
matching points; no future physical endpoints are disclosed.

## 5. The corresponding finite-cap rectangle and its limit scope

Use all finite-stage common-carrier, native source, true-exit and
positive-lag hypotheses of AGR14. Fill only residual-clock atoms;
the Gaussian-branch atoms retain their finite physical entropy jumps.
Denote every entropy and reserve in this NEW experiment by a tilde.
Let B_G^psi,C_G^psi be the physical-time/age Palm integrals of the
nonnegative quantities FCH6, with nu_a(dQ) and with c outside.
The same completed-graph boundary identity then gives

    [1-(gamma+c0)R] C_coarse^psi+A_initial
       +c_F I_res^psi+eta_p S_res^psi+B_res^psi+R_phys^psi
       +c B_G^psi+c C_G^psi
      <=F_fine^psi+(M_pair,M R/2)exp(-gamma T)
          +(Delta_R/4)H_res,act^psi
          +C_heat,R b H_res,old,log^psi+Exit_M.        (FCH13)

Here all symbols mean their tilde/new-experiment values; the tildes
are suppressed in the display only. c0=p tau A_j, eta_p=1/[2(p+1)],
and the bridge constants use the residual tilt. Gaussian branch
positive terms use the rate c nu_a ONCE. No AGR N_G or R_G is also
added: they belong to the different averaged-clock experiment.

First prove FCH13 on finite mark bands with full original remaining
marks explicit. On a compact classical source localization at fixed
cap and positive observer lag, the even Gaussian native means and
finite observed jump actions have the usual O(Q) small-Q bound.
For a direct check, let X_G be the pre-test tangent applied to this
finite population increment. Concavity and FCH7 give the exact squeeze

    0<=B_G+C_G=E^+-E^0-D_G<=X_G-D_G.

The last quantity is algebraically the same-base LHG N_G+R_G for the
particular incoming population being considered. This observation
does not identify populations from different clock experiments. Both
X_G and D_G have O(Q) small-mark bounds at the stated compact
classical/capped/positive-lag stage: the pre-tests are smooth with
controlled derivatives after Gaussian observation, the native fields
are locally C2, and Gaussian tails handle remote receivers. The
large-Q rate is finite and all capped tests and features are bounded.
Thus the signed means pass in their original even-compensated
convention. The favorable B_G+C_G pass by nonnegative monotone
convergence, with the squeeze controlling their small-mark tails. Full crossing marks precede each
honest source/clock removal, and the future residual observer remains
unstopped. These are the same localization orders as AGR/HC.

The safe native order is still classical index first at fixed
alpha,cap,positive fine lag; then cap removal; then a justified
native fine-window passage. FCH13 does not supply that last history
payment. In particular it neither identifies physical and residual
operational posteriors nor removes an additional velocity heat used
in a proposed comparison of them.

The next concrete test is whether the full finite common-channel
gap C_G and B_G control the enlarged-observer physical receiving
terms arising from the actual residual bridge. That comparison must
keep its exact Gaussian variance, source test and original mark rate.
