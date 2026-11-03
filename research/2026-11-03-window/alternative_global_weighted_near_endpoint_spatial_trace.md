# A global weighted near-endpoint spatial trace with a small physical source

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: complete new scoped auxiliary theorem; independent audit requested.
Root proposed the state-dependent receiving rate. The capped-clock
method is inherited from OLU/PST/HCT; the new interface is its exact
global positive velocity weight and the small source left by scaling
that weight.

## GWT1. Fixed positive weights and the true receiver source

Retain the exact original sharp-profile martingale and envelope
BAT1--2/PST: `M_t=U_alpha(t,X_t,V_t)`, immutable initial bit `I`,
`E|M_T-I|<=C alpha` including overshoot, and original same-time
spatial modulus with exponent `alpha/(1+sigma)`. The kinetic law
has the full original predictable even row. It is not changed below.

Choose ONCE

    m>=max(1,(d+sigma)/2),      R>=1,
    w_R(v)=(1+|v|^2/R^2)^(-m).                              (GWT1)

The scale `R` is fixed while the profile and observation limits are
taken. Define the actual receiving weight on the original jump
measure by

    c_R(v)=lambda(|v|+R)^(-d-sigma),
    omega_t(z)=c_R(V_(t-)) 1_(V_(t-)+z in B_R)/K_t(z).
                                                               (GWT2)

If the receiver is in `B_R`, then `|z|<=|V_(t-)|+R`, so the
full lower row implies `0<=omega<=1`. Its exact forward weighted
rate is

    a_R(v)=c_R(v)|B_R|
           =lambda |B_1| R^(-sigma)(1+|v|/R)^(-d-sigma).

It is globally bounded above by `C R^(-sigma)`, and the exponent
choice in GWT1 gives

    w_R(v)<=C_(m,d,sigma,lambda) R^sigma a_R(v).             (GWT3)

There is no incoming velocity cutoff. The receiving average is the
same deterministic original-profile predictor at every incoming
velocity:

    q_R(t,x)=|B_R|^(-1)int_(B_R) clip_[0,1]U_alpha(t,x,u)du.

It inherits the SAME spatial sharp modulus from the original
profile. No regularity of the actual posterior is inferred.

## GWT2. Exact capped POST fidelity under the weighted population

Let `H_t=1` for the conservative statement. More generally one may
use a genuine alive indicator `H_t=1_(t<tau)` without any velocity
bound. Multiply GWT2 by its predictable incoming flag `H_(t-)`
and form the actual weighted clock `A_t`. Its jumps are at most
one, and its intensity is at most `C R^(-sigma)`. Thus its
Poisson exponential bound holds with `B<=C T R^(-sigma)`.

Cap at a positive integer `n` using the predictable flag
`1_(A_(t-)<n)`. The capped clock is at most `n+1` pathwise.
The original unclipped martingale optional postvalue identity
gives a total true POSTerror at most `C(n+1)alpha`.
Since the receiving error is linear in the clipped value for
each fixed bit, compensation gives EXACTLY the rate `a_R(V_t)`
times `|q_R(t,X_t)-I|`. Combining with GWT3 yields

    int_0^T E[H_t w_R(V_t)1_(A_(t-)<n)
                                  |q_R(t,X_t)-I|]dt
                         <=C R^sigma(n+1)alpha.             (GWT4)

The same cap has

    P(A_T>=n)<=(eB/n)^n,              n>=B.                 (GWT5)

A source-caused stopping death still uses the PRE alive flag
and the ORIGINAL POSTprofile in the optional identity. It is
not required to create a surviving newborn. Only the ordinary
alive population is being classified. The argument does not
assert a martingale property for `w_R M`, clipped `M`, or the
weighted population itself.

## GWT3. Global spatial and outgoing observations

Use the actual subprobability population

    mu_R,i(t)=E[H_t w_R(V_t)1_(I=i) delta_(X_t,V_t)]

and either observation

    Y=X_t+N_a,             or             Y=X_t+hV_t+N_a,
    0<a<=C1 h^sigma,        h=exp(-S).                       (GWT6)

Here `N_a` is an independent isotropic stable spatial noise.
The exact spatial kinetic copy at fixed amplitude is included.
Define its weighted binary Bayes risk by the genuine two
observed densities, `R_R=int rho_R,0 rho_R,1/(rho_R,0+rho_R,1)`.

Let `theta_S=min(S,c_*/alpha)` and choose the same tolerance
as BAT, `epsilon=alpha theta_S/[16(1+sigma)]`. The original
predictor's separated level sets are at distance at least
`r_epsilon>=c exp(-theta_S/4)`. The capped receiver error costs
`C R^sigma(n+1)/theta_S`. Its saturated flag costs at most the
probability in GWT5, since `H w_R<=1`.

There is no velocity-tail term for the incoming observation.
For the outgoing observation, discard only
`|V_t|>r_epsilon/(8h)`. Its WEIGHTED mass is bounded directly by

    E[H_t w_R(V_t)1_(|V_t|>r_epsilon/(8h))]
       <= C_m R^(2m)(h/r_epsilon)^(2m)
       <= C_(m,R) h^(3m/2),                               (GWT7)

for small enough `h`. This uses the pointwise weight bound,
not a velocity moment assumption or a conditional tail theorem.
On the remaining set the ballistic displacement is safe. The
same subcritical noise moment as BAT bounds the noise failure
by `C h^(3kappa/4)`, `0<kappa<sigma`.

Consequently, uniformly in GWT6's amplitude range,

    int_0^T R_R(t,h,a)dt
       <=C_R (n+1)/theta_S+T(eB/n)^n+C_R exp(-cS).           (GWT8)

Choose `n` of order `log(e+theta_S)/log log(e^e+theta_S)`,
exactly as in the inherited cap optimization verified in BAT.
Writing `F(S)=log(e+S)/[S log log(e^e+S)]`, this gives

    int_0^T R_R(t,h,a)dt
         <=C_R F(min(S,c_*/alpha))
         <=C_R [F(S)+F(c_*/alpha)].                         (GWT9)

This is GLOBAL in observed position, in every dimension and order,
with no incoming velocity truncation or moment assumption. It
holds for the conservative weighted population and for any genuine
ordinary alive restriction. The constants retain the fixed `m,R`
and original sharp-family data.

## GWT4. The compatible weighted covariance mechanism

The weight in GWT1 is explicit and may differ from WPD's original
choice `m=1,R=1`. The same dynamic forcing-window proof extends
to this fixed weight. Indeed

    |grad log w_R|<=C_m/R,
    |D^2 w_R|/w_R<=C_m/R^2.

On a fixed small velocity shift, the weight ratio is therefore
uniformly comparable. These are exactly the local derivative and
far-arrival translation properties used in WPD2--5. Reducing the
structural threshold radius if necessary, the same two generator
inequalities and lower-sublevel ratio comparison prove WPD's
tail and clipped-loss floor with constants depending on `m,R`.

All weighted second moments are finite because `m>=1`.
The moment tensor's trace is now bounded by
`C_R` times the ordinary observed density, instead of being
identically that density. This is enough for its `L1` bound.
The tests `w_R,v_i w_R` and fluxes `v_i v_j w_R` are bounded
with bounded required derivatives. Their original generators
are uniformly bounded at fixed `m,R`; all actual divergence
and time-face terms are therefore finite. The WPD/Serre
argument gives the same scale-dependent density estimate,
with its fixed-weight constants retained.

The conditional forcing-window statements also extend, so the
recent-death and actual finite-variation/decay population results
RDP/FVP/DCP may use this fixed weight with their proofs unchanged.
This is a verification of their exact weight properties, not an
assertion that arbitrary terminal weights are admissible.

## GWT5. Scaling the weight leaves only a small genuine physical source

For the conservative weighted population (`H=1`), the scalar
weight generator has the uniform bound

    |L_k w_R(v)|<=C_(m,d,sigma,Lambda) R^(-sigma).           (GWT10)

To verify it, evenness gives its symmetric second difference.
That difference is bounded by
`C_m min(|z|^2/R^2,1)` uniformly in the receiving base. Its
stable integral is `C R^(-sigma)`. No derivative of the actual
coefficient is taken.

Let `rho_R,i(t,dx)` and `j_R,i(t,dx)` be the weighted spatial
mass and flux of each immutable color. The ORIGINAL Dynkin
formula gives the exact spatial balance

    partial_t rho_R,i+div_x j_R,i=xi_R,i,
    xi_R,i(dt,dx)
        =E[1_(I=i)L_k w_R(V_t) delta_(X_t)(dx)]dt.           (GWT11)

These are signed physical source measures, and

    sum_i ||xi_R,i|| <= C T R^(-sigma).                    (GWT12)

They cannot be dropped when using a copied-information identity.
They are small as `R` increases. The spatial flux is finite at
each fixed `R` because `|v|w_R(v)` is bounded. For a killed
population the actual true POSTdeath source must additionally
be retained; GWT11--12 by themselves are the conservative claim.

If the original initial velocity lies in a fixed compact set,
the actual weak-critical maximal stable tail gives, uniformly
over `0<=t<=T`,

    E[1-w_R(V_t)]<=C_(m,T,initial) R^(-sigma).               (GWT13)

Indeed `1-w_R<=C_m min(|v|^2/R^2,1)`, and integrating the
actual upper tail `P(sup|V|>r)<=C T r^(-sigma)` above the fixed
initial threshold proves the estimate. Without that initial
bound, dominated convergence still gives convergence to zero
for a given cadlag law, but no structural rate is asserted.

## GWT6. Exact uniform-copy current transfer, with all four faces

Work in the already proved EWR spatial-copy scope, with physical
time `[0,T]`, copy time `[z0,Hc]`, and a fixed `C1` rectangle
weight `chi(t,z)`. Write `D=partial_t-partial_z` and let

    E_R(t,z)=int rho_R,1(t,z,y)^2/rho_R(t,z,y)dy

be the observed weighted binary information. The perspective
has component derivatives between `-1` and `1`. Since the
weighted color measures are dominated by the ordinary ones,
GWT13 and contraction of convolution give

    |E_R(t,z)-E(t,z)|<=C R^(-sigma)                         (GWT14)

uniformly in physical time and ALL positive copy times.

The correct source coefficient is

    Phi_b(xi)=int [(2b-b^2)xi_1-b^2 xi_0].

Its absolute value is at most the sum of the two source total
variations. Convolution does not increase those variations.
Define the source-corrected signed rectangle work by

    W_R=int chi [D E_R-Phi_(b_R)(xi_R)],
    W=int chi D E.                                        (GWT15)

For `d_R=E_R-E`, the EXACT integration-by-parts difference is

    W_R-W
       =int_(z0)^(Hc) [chi d_R]_(t=0)^(t=T) dz
        -int_0^T [chi d_R]_(z=z0)^(z=Hc) dt
        -int_rectangle (D chi)d_R
        -int_rectangle chi Phi_(b_R)(xi_R).               (GWT16)

All four faces and the true signed weight source are present.
Equations GWT12--14 therefore imply

    |W_R-W|<=C_(T,Hc,chi,m,initial) R^(-sigma),             (GWT17)

uniformly in the lower copy floor `z0`. This is a signed current
transfer. It may equivalently be read as a distributional
rectangle identity using the positive-copy continuous information
faces, and does not assert separate absolute integrability of
an unpaid original transport score. It preserves the nonnegative
copy-heat term inside `D E`.

## Remaining gates and exact provenance

The weighted trace can now be arbitrarily close to logarithmic
power one, while the same fixed positive weight has a checked
covariance mechanism and only a small genuine mass source when
scaled. These are compatible actual-law interfaces. They do not
supply HCT's missing critical `1/h` score, identify conditional
velocity information with a spatial dyadic decrement, or erase
EWR's positive copy heat. No unrestricted target resolution is
claimed.

- PST, `../2026-11-02-evening/copy_original_profile_spatial_trace_poisson.md`,
  `3bbea01809952f61915f6758eaa86d7ff5164f93`.
- HCT, `../2026-11-02-evening/root_local_spatial_trace_higher_clock_cap.md`,
  `3ef54b65fbe7918bba6f1510718d269112249297`.
- BAT, `alternative_bounded_alive_spatial_trace_near_log_endpoint.md`,
  `05940f0e05aa4980508ae862a37c20d92e6c699e`, audited in
  `162a64cd2a070e69356f41292654dd7be96e549b`.
- WPD, `alternative_weighted_pointwise_decoder_all_dimensions.md`,
  `c465ab198d25b3592c4e65e8d1080c038608efbc`.
- EWR, `../2026-11-02-evening/root_exponential_rectangle_current_reduction.md`,
  `eef042befe06f2fde5a5e206bba7b154bb39a08b`.

The actual weak-critical tail used only in GWT13 is the inherited
MRP/EBR upper-row estimate already used by PST. All new source
and transfer bounds above are direct calculations on the same law.
