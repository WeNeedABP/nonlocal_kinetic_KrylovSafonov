# A first successful actual annular window without a likelihood loss

Date: 2026-11-03. Author: `/root/communication`.
Status: complete auxiliary stopping/clock construction; independent audit
requested. Abbreviation: FSW. No spatial-copy purity or target closure is
claimed. The new point relative to MIL is to wait for a naturally occurring
window and keep the original path, rather than change its row on a
prescribed window. Failed windows and the selected incoming state remain.

## FSW1. Actual row and normalized clock

Fix R>0, `0<delta<1/8`, and a deterministic multiplier a_R>0. Put

    h_R=R^sigma/a_R.

Suppose an existing actual kinetic law has X'=V, no continuous velocity
martingale, zero symmetric-truncation drift, and an even predictable row
bounded above by `a_R Lambda |w|^(-d-sigma)dw`. On `|w|<=R` it is bounded
below by the corresponding lambda row. Larger jumps may be absent or
present. The two main cases are a_R=1, h_R=R^sigma for the original full
row, and a_R=R^(sigma-2), h_R=R^2 for MIL's normalized truncated row.

Augment the original law causally with rejected proposals so that all
potential marks `|w|>delta R` form a Poisson random measure with
compensator

    a_R nu(dw) du dt,        0<u<Lambda.

An actual mark is accepted when u is below the actual relative row.
One direct construction adds rejected marks with compensator equal to
the upper row minus the original row, and assigns the u coordinate
uniformly below or above the acceptance boundary as appropriate. The
total marked compensator is deterministic. Its counting law is therefore
Poisson relative to the enlarged filtration. Original martingale
properties are preserved by this causal randomization. On marks at most
R, `u<=lambda` guarantees an actual jump.

Take one fixed open ball K compactly contained in
`{z:1/4<|z|<1/2}`. In each disjoint deterministic block
`[jh_R,(j+1)h_R]`, call the potential clock successful if it has exactly
two marks above delta R: the first in the time fraction `(1/8,3/8)`,
the second in `(5/8,7/8)`, both increments in R K and both u tags at most
lambda. There are no other potential marks above delta R in the block.

The conditional success probability, given the entire incoming history,
is exactly

    p_delta=exp[-Lambda h_R a_R nu(|w|>delta R)]
             [lambda a_R h_R nu(R K)/4]^2
           =c_K exp(-C delta^(-sigma)) >0.                  (FSW1)

It is independent of R and of the incoming history. Conditional on
success, the two time coordinates are uniform in their specified
subintervals, the marks have density `1_(R K)nu/nu(R K)`, and these four
variables are mutually independent and independent of the incoming
history. All these are assertions about the potential clock only.

## FSW2. First success and the exact color budget

Let J be the index of the first successful block among j=0,...,N-1.
On success put S=J h_R and T=(J+1)h_R; on failure put T=N h_R.
The terminal T is a stopping time. The selected start S, on success,
is generally NOT a stopping time. Independent increments of the
potential clock give

    P(success)=1-(1-p_delta)^N.                              (FSW2)

Let the immutable bit I be retained and suppose the actual wrong color
`C_t=|c(t,Z_t)-I|`, with `0<=c<=1`, has

    C_t=C_0+N_t+B_t,
    E C_0<=m,       E TV(B)_[0,N h_R]<=s,

where N is a true martingale and B is continuous finite variation.
Then optional sampling on the ORIGINAL path gives

    E C_T<=m+s.                                             (FSW3)

There is no factor p_delta^(-1) or exp(C delta^(-sigma)) in this
unconditional endpoint bound. Conditioning on successful completion
would divide only by its total probability in FSW2. Many microscopic
blocks can make that probability close to one.

There is also the uniform path bound

    P(sup_(t<=N h_R) C_t>eta)<=min(1,(m+s)/eta).              (FSW4)

Indeed write B=B^+-B^- and apply the nonnegative-submartingale maximal
inequality to C+B^-=C_0+N+B^+. Its terminal expectation is at most m+s.
Consequently an arbitrary selected time in the successful block has
the same high-probability fidelity statement. Integrating FSW4 gives
the safe expectation bound

    E C_S 1_success <= D[1+log(1/D)],  D=m+s<=1.             (FSW5)

The sharper stopping-time mean FSW3 is NOT automatically available at
S. The successful window is not substituted for a future-independent
source interval.

## FSW3. Conditional small residual and the actual two-time channel

On a successful block, define its annular-only ideal path from its
TRUE incoming phase by retaining the two actual large marks and deleting
only the smaller velocity martingale in this comparison. If M starts
at zero at S and consists of the actual marks at most delta R, then
throughout this block

    V_t-V_t^A=M_t,
    X_t-X_t^A=integral_S^t M_r dr.                           (FSW6)

The smaller martingale retains its characteristics after conditioning on
the complete potential clock of this finite block. Here is the precise
reason. Conditional expectations of bounded functions of that Poisson
clock are martingales generated by its marked jumps; they have no common
jumps with the smaller physical martingale. Product-martingale
orthogonality therefore preserves the latter's martingale identities
under that initial clock enlargement. Apply the same argument to its
compensated square. The row can still read the whole ACTUAL past; no
independence of the residual from earlier large marks is asserted.

The upper row gives the deterministic bracket bound

    integral_S^(S+h_R) integral_(|w|<=delta R)
                 |w|^2 n_t(dw)dt <= C delta^(2-sigma)R^2.

Conditional Doob and Cauchy--Schwarz yield, given the incoming history
and success in this block,

    E sup |V-V^A|^2 <= C delta^(2-sigma)R^2,
    E sup |X-X^A|^2 <= C delta^(2-sigma)(h_R R)^2.            (FSW7)

The event that earlier blocks failed is measurable at this block's
start. Summing the conditional estimates over the first successful
index consequently gives FSW7 for the selected block, multiplied by
P(success) if its error is set to zero on failure. In particular no
inverse success-probability factor appears in its conditional-on-success
version either.

Given the selected incoming phase, selected block index and success,
the ideal endpoint is the explicit two-mark channel

    V_T^A=V_S+w_1+w_2,
    X_T^A=X_S+h_R V_S+(T-t_1)w_1+(T-t_2)w_2.               (FSW8)

The previous failures affect the incoming phase distribution. They do
not change the conditional law of the two successful marks just stated.
For fixed separated t_1,t_2, the mark-to-phase map is invertible, with
determinant `|t_2-t_1|^d`. Thus this conditional ideal channel has a
genuine continuous phase component at scales `(h_R R,R)`. This is a
statement about its ideal endpoint, not an actual endpoint density.

After an INDEPENDENT nondegenerate Gaussian observation at those scales,
FSW7 gives the colored joint-law comparison

    TV(Law(I,T,Z_T+G_R;success),
       Law(I,T,Z_T^A+G_R;success))
          <= C delta^(1-sigma/2) P(success).                (FSW9)

Here the same subprobability mass and the same immutable label and
selected time are retained. Conditional-on-success normalization removes
the displayed mass factor. As in MIL, Gaussian translate total variation
is bounded by whitened displacement. No rough c value is evaluated at
the ideal endpoint in obtaining FSW9.

## FSW4. Random inspection also pays endpoint receiving energy

There is a useful variant in which the endpoint energy, rather than only
its ordinary-time integral, is paid. Independently of the ENTIRE original
physical path and potential clock, choose theta_j uniformly in `[7/8,1]`,
and reveal it at the start of block j. Inspect at
`T_j=(j+theta_j)h_R`. Require the first potential mark in `(1/8,3/8)` of
the block, the second in `(5/8,3/4)`, both with the previous mark/tag
constraints, and no other potential mark above delta R before T_j.
The first successful inspection, capped at N h_R on failure, is again
a stopping time in this independently enlarged filtration.

The success probability averaged over theta_j is a positive number
`pbar_delta` independent of R and the incoming history, bounded below by
`c exp(-C delta^(-sigma))`. Thus FSW2 holds with pbar_delta. Conditional
on theta_j the clock, residual and ideal-channel arguments are unchanged;
the duration is between 7h_R/8 and h_R. FSW3--4 and FSW7--9 therefore
hold for this variant with unchanged structural types of constants.

Let `G_t=Gamma_(n_t)c(t,Z_(t-))`, and suppose
`E integral_0^(N h_R) G_t dt<=E_jump`. Writing H_j for the event that
all earlier inspections failed, the selected endpoint satisfies

    E[1_success G_T]
       =sum_j E[H_j 1_(success at j) G_(T_j)]
       <=sum_j E[H_j G_(T_j)]
       <=(8/h_R) E integral_0^(N h_R) G_tdt
       <=8 E_jump/h_R.                                    (FSW10)

The last averaging is legitimate because theta_j is independent of the
original path and H_j. The physical row has NOT been allowed to read
this external inspection variable. Dropping the CURRENT success event
before averaging is essential. The previous-failure indicator may be
retained or dropped in the resulting integral. An independent continuously
distributed inspection time does not coincide with a physical jump, so
the pre-jump energy convention is consistent at T_j.

Take an independent velocity-copy density eta_R supported in B_R with
`eta_R<=C R^(-d)`. The original lower row gives the POINTWISE comparison

    eta_R(w)dw <= C h_R n_t(dw).                            (FSW11)

Apply the elementary receiving/Bayes competitor inequality on the SAME
subprobability population `1_success Law(I,T,Z_T)`. With its own
posterior and with the selected time T INCLUDED in the observation,

    E[1_success Var(I | T,X_T,V_T+W_R; success population)]
       <=2 E[1_success |c(T,Z_T)-I|^2]
           +C h_R E[1_success G_T]
       <=C(m+s+E_jump).                                    (FSW12)

The first error is bounded by the original stopping-time wrong-color
mean, since `0<=|c-I|<=1`. This is an alpha-free local receiving trace
at the actual end of the successful two-time window. If the three
original budgets are O(alpha), the RIGHT side is O(alpha), with no
likelihood or inverse pbar_delta factor. Normalizing the successful
population divides only by its total mass; that mass tends to one as
the number of available blocks grows.

For an independent Gaussian velocity copy of width r=R/K, K>=1, the
same split inside/outside B_R instead gives

    risk <= C_K(m+s+E_jump)
                  +C P(success) exp(-c K^2),               (FSW13)

by LRV's true tail bound. No spatial coordinate is blurred in
FSW12--13. Thus the actual selected population now has BOTH a paid
velocity-copy trace and the ideal two-mark smooth-observation comparison.
The missing component is specifically the additional spatial blur of
width h_R R, rather than an unpaid endpoint energy in this variant.

## FSW5. What the construction improves, and what it does not

The successful microscopic window occurs on the ORIGINAL path. Its
endpoint is a true stopping time, and hence its original color mean
has the original budget. The small residual is controlled on that
window without first changing all finite-annulus rates. This avoids
MIL's likelihood amplification for this particular random-time
experiment. For a fixed delta, the number of available microscopic
blocks tends to infinity as R tends to zero on a fixed physical horizon
in either of the two normalizations displayed in FSW1.

The selected incoming state is nevertheless whatever the original
process reached after every failed block. Failed increments cannot be
deleted, and their effect cannot be replaced by a common starting phase.
The selected start is anticipatory, with only the stated path-maximal
bound. Receiving energy at a stopping endpoint is not controlled merely
by stopping-time status; FSW4 uses its additional independent inspection
clock to supply that control for the specified variant.

Finally FSW9 compares ALREADY observed laws. FSW3 gives purity before
the new spatial observation, not after it. A common ideal endpoint
component for two populations requires a paid overlap or closeness of
their selected incoming populations. Neither that common component nor
the preservation of labels by spatial blur follows from FSW1--9.
The unresolved common-profile dynamical trace is therefore still real,
even after the endpoint energy is paid by FSW10--12.

Provenance: the exact original maximum/optional bounds and actual renewal
cautions are also recorded in `../2026-10-28/AUDIT.md`, Sections 1 and
4--5 (`f86094a120c644f80c6bcbe84bd4f91f9aacf408`). The full-clock
orthogonality argument is the same legitimate conditioning mechanism
used by TGI2/CPC and the inherited full-clock Fourier estimates.
MIL supplies the separate prescribed-window change-of-law experiment.
FSW combines these inputs into a first-success ORIGINAL-path channel;
it does not claim a new martingale maximum inequality or a spatial trace.
