# Base-frame receiving heights and a posterior spatial decomposition

Date: 20 November 2026. Author: `/root/native_challenge`.
Status: exact finite-channel inequalities on one declared physical
PRE-frame source. The transfer to operational mirror histories and
their singular mark/age weights is NOT proved by this note.

## 1. The precise issue and source conventions

Two low native heights may occur at the same position and different
velocities. The sharp full-phase modulus alone does not make their
spatial supports separated. A common real receiving velocity does
remove that ambiguity, but its cost must use the actual source law
and the same observer posterior.

The complete finite-frame theorem
`root_convex_height_observer_and_finite_frame.md`, blob
`ed9a28cceb10c0c65171f68427f377a52c65ff9e`, and the finite-cap Hellinger
rectangle `challenge_finite_cap_hellinger_signed_rectangle.md`, blob
`5352fbe7d36674c77cd31754d1a9e06c1c580301`, were read. This note retains
a stronger version of their positive entrance term. It also uses the
native global lower-height barriers explicitly recorded in PH21 of
the power-height source and in the actual endpoint classifier
`3a8436597b34cf9fcb7d5f9f0f3dd2e298701c33`.

Fix a physical time, the genuine incoming original history law, and
one declared BASE observation K. Any future clock in K is held fixed
on this conditional fibre and excludes the physical mark about to be
inserted. Let mu be the common finite incoming carrier, possibly
retaining an analysis-only anchor/history label. Both deterministic
height fields h_i>=0 are evaluated on that carrier. Subpopulations may
be used if every displayed source term keeps their actual parent.

Set `u_i=1+tau h_i`, `F(u)=u^(-p)`, p,tau>0, and

    a_i(y)=int K(y,z)F(u_i(z))dmu(z),
    e(y)=sqrt(a0(y)a1(y)), E=int e,
    T_i(y)=e(y)/(2a_i(y)),
    J_K(u)=E.                                          (SP1)

Begin with bounded positive heights and finite source localization.
All later extensions require integrability of the displayed receiving
mean, not merely finiteness of E.

## 2. Retain the FULL base-frame height Bregman remainder

For any positive mean-height pair m_i define

    B_K(u,m)=J_K(m)-J_K(u)-DJ_K(u)[m-u]>=0.             (SP2)

Joint observed-height convexity proves its sign. The former displayed
strict convexity margin is a lower bound for B_K; the present argument
needs B_K itself and does not silently identify those two quantities.

It is legitimate to retain this FULL remainder with exactly the same
incoming heat debit. If K'=Qobs K is a common further observation,

    J_K'(m)-J_K'(u)
      =DJ_K(u)[m-u]+B_K(u,m)
         +[J_K'(m)-J_K(m)]-[J_K'(u)-J_K(u)].           (SP3)

The first bracket is nonnegative by data processing. Dropping it
leaves the previous frame inequality with B_K in place of its smaller
strict-convexity lower margin. Thus this is an allowed strengthening
of the original positive entrance reserve, with no new source law or
frame cost.

Euler homogeneity gives an exact identity especially useful for actual
receivers:

    p sum_i int F(u_i)(m_i/u_i) K^*T_i dmu
       =B_K(u,m)+(p+1)E-J_K(m)
       <=B_K(u,m)+(p+1)E.                            (SP4)

Indeed `DJ_K(u)[m-u]=-p sum_i int F(u_i)(m_i/u_i-1)K^*T_i dmu`.
No estimate of an unbounded T_i, no output-row resampling and no
source/receiver symmetry enter SP4.

For a genuine original variance mark Q, let

    m_i(z,Q)=E[1+tau h_i(t,x,v+W_Q)|actual incoming z,history,Q].

This is precisely the deterministic conditional mean at the arithmetic
bridge entrance, including the original receiver at a true box exit.
SP4 therefore controls ACTUAL receiving height with the SAME base-frame
first variation used for the signed Palm cancellation.

## 3. A finite original channel and its explicit constants

Fix `0<Q_-<Q_+<infinity`, let

    J_Q=[Q_-,Q_+],  ell_Q=int_(J_Q)nu(dQ)>0,
    B_band=int_(J_Q) B_K(u,m(Q))nu(dQ).                (SP5)

Choose a bounded common receiving velocity ball B_v of positive volume,
and restrict sender velocities to |v|<=V. The actual original Gaussian-
tilted endpoint laws on this finite band have a uniform density lower
bound

    p_(z,Q)(u-v)>=k_B>0,
        |v|<=V, u in B_v, Q in J_Q.                  (SP6)

For example, if the available endpoint density dominates a_- times a
Gaussian with covariance cQ I, c in [c_-,c_+], then the valid constant

    k_B=a_-(2pi c_+Q_+)^(-d/2)
          exp[-(V+sup_(u in B_v)|u|)^2/(2c_-Q_-)]

works. The actual repository endpoint normalization may set c=1.
Only its certified lower domination is needed. A large receiving ball
or mark band changes these constants and their rate ell_Q; they are
not free parameters after this display.

Define the genuine receiving integrals

    R_i(x)=int_(B_v) h_i(t,x,u)du.

Then `m_i(z,Q)>=tau k_B R_i(x)` on the sender velocity core. Integrate
SP4 over J_Q to obtain

    p tau k_B ell_Q sum_i int_(|v|<=V)
                     [F(u_i)/u_i] K^*T_i R_i(x)dmu
         <=B_band+(p+1)ell_Q E.                       (SP7)

The original incoming carrier and original Q law are retained. It is
not a source budget conditioned on a newly selected future event.

## 4. The exact Hellinger posterior-pair measure

Let

    pi_i(dz|y)=F(u_i(z))K(y,z)dmu(z)/a_i(y),
    dLambda=e(y)pi_0(dz0|y)pi_1(dz1|y)dy.              (SP8)

Lambda has total mass E. Its colour-i marginal is exactly
`2 T_i(y)F(u_i(z))K(y,z)dmu(z)dy`. Any positive restriction of Lambda
has marginal bounded above by this one. This identity is what matches
the posterior-pair calculation to SP7; no arbitrary coupling with a
different source marginal is used.

Suppose a number G>0 and a distance rho>0 have the following actual
receiving-field property:

    h_0(t,x0,u)+h_1(t,x1,u)>=G
       whenever |x0-x1|<=rho and u in B_v.             (SP9)

Let E_near be Lambda's mass on the set where both sender velocities
are at most V, both sender heights h_i(z_i) are at most L, and
`|x0-x1|<=rho`. On this set `R_0(x0)+R_1(x1)>=|B_v|G` and
`u_i<=1+tau L`. Integrating and using the exact marginal domination
in SP8 and then SP7 gives

    B_band >= ell_Q A E_near-(p+1)ell_Q E,
    A=p tau k_B |B_v|G/[2(1+tau L)].                  (SP10)

Every factor two is explicit: it comes from e pi_i=2 T_i F_i K mu.
Neither a density of the actual velocity marginal nor a kernel lower
bound at a singular posterior-selected velocity is required. Both
colours are sent to the SAME Lebesgue receiving ball.

For the native uncapped heights, their lower barriers and same-time
sharp modulus imply

    G_alpha(rho)=[1-rho^(alpha/(1+sigma))]/alpha-2c_floor. (SP11)

Use only its positive range. For `rho=exp[-(1+sigma)z]` and
`alpha z<=1`, this is at least `(1-exp(-1))z-2c_floor`.
For concavely capped heights, the guaranteed gap is instead
`rho_M((G_alpha)_+)`; that actual cap floor must remain in SP9--10.
The common receiving velocity is why only spatial separation enters.

## 5. Near/far decomposition without assuming spatially separated supports

The complement of E_near is contained in three explicit types of pair:
one high sender height, one sender outside the velocity core, or a
spatially far pair. The first two masses obey

    Err_height<=C M_raw (1+tau L)^(-p/2),
    Err_velocity<=sum_i sqrt(M_(1-i)^F M_i^(F,tail)),  (SP12)

where M_i^F is the feature mass and
`M_i^(F,tail)=int_(|v|>V)F(u_i)dmu`. These are the same-source
Hellinger Cauchy--Schwarz estimates. M_raw may be taken as the sum of
the two unweighted prior masses. No a priori velocity tail has been
assumed for an operational mirror law.

For the spatially far part specialize K to the inverse-sheared common
Gaussian with actual covariance

    2b [[S2,-S1],[-S1,S0]] tensor I_d,
    a=S1/S0 in [0,r],  D=S2-S1^2/S0>0.                (SP13)

The adjusted output `y_x+a y_v` equals latent `x+a v` plus an
independent Gaussian of covariance 2bD I_d. On the velocity core,
if `rV<=rho/4` and `|x0-x1|>rho`, then
`|(x0+a v0)-(x1+a v1)|>rho/2`. At least one of the two conditional
Schur-noise displacements from the same adjusted output has size
greater than rho/4. Conditional Hellinger Cauchy--Schwarz, BEFORE any
clock average, therefore proves

    Err_far<=min(E, C_d M_raw exp[-c_d rho^2/(bD)]).    (SP14)

This does NOT require the two entire latent supports to be spatially
separated. It is a bound on the far portion of the actual posterior-pair
measure. The constant Gaussian covariance and its independence from
the entire latent prior on this clock fibre are the relevant inputs.

Combining the decomposition with SP10 gives, whenever A>p+1,

    (A-p-1)E<=B_band/ell_Q
                   +A(Err_height+Err_velocity+Err_far).         (SP15)

For example, choose L=zeta G with fixed zeta>0. If tau G is large
enough that tau zeta G>=1, then
`A>=p k_B|B_v|/(4zeta)`. Choosing
`zeta<=p k_B|B_v|/[8(p+1)]` ensures A>=2(p+1), and

    E<=2 B_band/(ell_Q A)
                       +2(Err_height+Err_velocity+Err_far).    (SP16)

This is a source-paid spatial decomposition. Near-position overlap of
low-height senders forces a large ORIGINAL receiving-height entrance
reserve. Far-position posterior pairs instead pay the actual Schur
Gaussian tail. Pure velocity separation is not simply assumed absent.

## 6. Exact remaining carrier and rate obligations

SP15--16 apply to a PHYSICAL PRE-frame feature pair and its full
base-frame Bregman entrance reserve. The clock-averaged Schur tail can
be combined with a proved trimmed-clock/two-broad-mark bound, retaining
its actual normalization. That clock estimate is a separate theorem.

The finite receiving-band rate ell_Q in SP15 is essential. Multiplying
SP15 by an arbitrary singular history weight, such as 1/r, also
multiplies B_band by that weight. The original rectangle does NOT
automatically contain that larger favorable source. A rare broad
future-clock event cannot be canceled against ell_Q without a proved
joint original Palm identity and the correct source/observation frame.

Likewise the actual arithmetic bridge has endpoint-weighted heights
under a receiving Palm law, while the frozen incoming mirror retains
pre-heights but has an extra actual current displacement. Neither is
the physical pre-frame prior of SP1 by notation alone. Applying SP15
there would require its OWN same-carrier receiving reserve or an
explicit comparison paid by the existing signed source terms.

In particular one cannot replace a future broad mark by a current
receiving mark and retain the old posterior for free: the base observer
excludes the inserted current mark, whereas the broad future mark is
part of its covariance. SP3 solves the original finite entrance frame
change, but does not identify these two experiments.

The next concrete task is this carrier/rate transfer for one of the two
actual rectangle histories, retaining the full entrance B_K from SP2.
SP15 is an exact new input to that task, not a completed history payment
or an unrestricted target theorem.
