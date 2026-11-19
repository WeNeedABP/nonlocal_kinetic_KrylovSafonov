# Separate actual forecast laws and one summed first-exit source gate

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **SFS32**, version 1.
Status: proved actual-law extension of SHF32 and a conditional native
closure. The one net history defect below remains unproved.

Unlike an immutable-tag statement for one Markov law, the honest
first-height-exit decoder needs only two actual laws, each with its
own paid source. Their physical forecast rows may differ. Uniform
NDF spatial regularity and full support still force their original
position occupations to overlap. Allowing separate rows removes
conditional sign cancellation BETWEEN the tags from the frozen
source dual; it does not remove cancellation within either tag.

## 1. Exact sources and conventions

Read completely: SHF32,
`native_single_hinge_first_exit_forecast_source.md`, frozen
`e2c12a59e6c07b3407c1b06bbd38066a7c866f74`; FCF32,
`native_forecast_source_feedback_and_communication.md`,
`84cefccbfd835d4aa7301ec3c83b4af1eb631d1d`, and its full audit
`60685c8901593f349f8cfa246e83d253ce6d35e4`; and GND32,
`alternative_global_net_forecast_source_dual.md`,
`46e823cf5b30ee796925c1283e86fd4170c44aac`, with full independent
audit `f3438534c14e9a1290f6af5d31c5107be4612942`.
The full PFC/NDF/ZDH mechanisms were read at the exact hashes in
those notes. SFS uses their already constructed bounded original
hinges; it does not assert an original martingale representation
under a new row without retaining its source defect.

Fix the same physical forecast coordinate for both laws,

    Y=X+(T_*-t)V,       0<=t<=H<T_*.

Let the deterministic initial weights p_0,p_1 be positive and sum
to one. For each i use its original native anchor z_i and original
bounded hinge H_i. These are ONE common pair of deterministic fields
with

    0<=H_i<=1, H_0 H_1=0, b_*H_i>=-s_j,
    beta_j=sum_i p_i[1-H_i(0,z_i)]->0 first in j.        (SFS1)

Here b_* uses the original k_* in `[lambda,Lambda]`; `s_j` is the
same original FCF/ZDH source rate and tends to `O(sqrt(alpha))` in
the ordered limits. All full velocity receivers are retained.

Each law P_i will have its OWN deterministic row

    q_i(t,Y,w),       ell<=q_i<=U,
    ell=lambda/2, U=Lambda+lambda/2,                    (SFS2)

even in w. The row is used on every path of that law, including
after its own source stops. We do NOT identify the two-law mixture
as a common phase Markov family when q_0 and q_1 differ. The
appropriate NDF statement is applied separately to each genuine
conservative forecast family.

Fix `0<eta_h<1`, define each actual first own-height-loss time

    tau_(h,i)=inf{t:H_i(t,Z_t)<=1-eta_h},
    tau_i=tau_(h,i) wedge tau_(B,i),                   (SFS3)

and retain its honest original source-box exit tau_(B,i). The alive
record includes the stopping jump in predictable left-limit form.
No post-exit row is changed, and true exit values are not clipped.

## 2. Frozen two-population source optimum

Fix a symmetric finite annulus C and put each row equal to ell on
its complete complement. Write m=(ell+U)/2, r=(U-ell)/2. For frozen
whole histories M_i, let rho_(i,t) be the ENTIRE conservative
forecast marginal under P_i, including its dead records, and define

    A_i(t,y,w)=E_i[alive_i delta_w^2H_i(t,Z_t)|Y_t=y],
    B=-2 sum_i p_i int_0^H E_i[alive_i
                    (T H_i+L_(ell,C^c)H_i+s_j)]dt.     (SFS4)

Write int_i for integration against `dt rho_(i,t)(dy) nu|C(dw)`.
The SUMMED net original source loss of two allowed rows is

    x(q_0,q_1;M_0,M_1)
       =-sum_i p_i int_0^H E_i[alive_i(b_(q_i)H_i+s_j)]dt
       =(1/2)[B-sum_i p_i int_i q_i A_i].              (SFS5)

Only the total loss is required. The exact minimum of its positive
part is

    D_sep(M_0,M_1)
      =(1/2)[B-sum_i p_i int_i(m A_i+r|A_i|)]_+.       (SFS6)

Indeed, each row `q_i=m+r sign(A_i)` maximizes its scalar action
at every physical time, forecast value and mark. No vector dual,
future multiplier or choice of a favorable label is involved.

The original positive source reserves `R_i=b_*H_i+s_j>=0` remain
explicitly present:

    B=sum_i p_i int_0^H E_i[alive_i int_C k_*delta^2H_i nu]dt
      -2 sum_i p_i int_0^H E_i[alive_i R_i]dt
      -sum_i p_i int_0^H E_i[alive_i
                   int_(C^c)(ell-k_*)delta^2H_i nu]dt. (SFS7)

All expectations here belong to the NEW respective histories. The
last term is the literal full exterior difference. Its fixed-stage
or native control is not inferred from a different law.

## 3. Two actual causal self-consistent constructions

For eps>0, `r0(w)=min(|w|^2,1)`, use the current conditional moment
of each candidate marginal to set

    q_i(t,y,w)=m+r A_i(t,y,w)/sqrt(A_i(t,y,w)^2+eps^2r0(w)^2)
                                      on C,
    q_i=ell                            on C^c.         (SFS8)

Construct these two laws INDEPENDENTLY. For each i, the same weighted
conditional-RN estimate as FCF/PFC makes its accepted finite proposal
measure TV-Lipschitz in its current augmented marginal. The bounded
observable is `alive_i delta^2H_i`; the positive minimum of r0 on
the fixed annulus is retained in the continuity constants. The full
constant-ell kinetic core and finite proposals therefore give an
actual positive renewal/Picard solution and its interlaced path law.

The augmented baseline records both honest stops. Identical coupled
paths up to a proposal have identical stop records. No continuity of
first hitting under weak convergence, and no positive density of the
forecast marginal, is needed. Once its deterministic marginal flow
is fixed, q_i is an ordinary deterministic function `(t,y,w)` for
the entire conservative family of that i. Neither construction reads
the other law or imports its source budget.

For the resulting ACTUAL histories, the scalar smoothed-sign bound
gives

    [x(q_0,q_1;M_0,M_1)]_+
        <=D_sep(M_0,M_1)+e_reg,
    e_reg=(r eps H/2)int_C r0 nu
                           <=(r eps H/2)int r0 nu.      (SFS9)

The weights sum to one, so there is no extra factor two. The full
last integral is finite for every sigma in `(0,2)`. The constants
of the actual fixed-stage construction may depend on the annulus,
eps and the classical fields; the paid error does not contain the
uncontrolled count `nu(C)`.

## 4. One summed source still controls BOTH exit losses

Apply stopped Dynkin separately to the two own hinges and sum with
the original weights. Exactly,

    sum_i p_i E_i[1-H_i(H wedge tau_i,Z_(H wedge tau_i))]
       =beta_j+s_j sum_i p_i E_i[H wedge tau_i]+x
       <=L_j:=beta_j+s_j H+D_sep+e_reg.                (SFS10)

Every stopped deficit on the left is nonnegative. Let
`E_(h,i)={tau_(h,i)<=H, tau_(h,i)<=tau_(B,i)}`. On this event its
own deficit is at least eta_h. Consequently

    sum_i p_i P_i(E_(h,i))<=L_j/eta_h.                 (SFS11)

There is no possibility of hiding one large nonnegative height-exit
loss behind a negative loss of the other law. An initial deficit is
already included in beta_j. True source-box exits are paid separately
by their actual probabilities. A jump causing both exits is included
with its literal value in SFS10 and SFS11.

Before each own stop, a jump to any receiver with
`H_i(t,x,v+w)<=1-eta_h` is the first height-exit jump. It can occur
at most once while alive. Annular compensators followed by monotone
convergence therefore give

    sum_i p_i E_i int_0^H alive_(i,t-)
      int q_i(t,Y_(t-),w)
          1_{H_i(t,X_(t-),V_(t-)+w)<=1-eta_h}nu(dw)dt
                                 <=L_j/eta_h.         (SFS12)

Continuous height exits only increase the probability bound and do
not add a jump count. Infinite small-jump activity is fully retained.

## 5. Different forecast rows still force common original-position mass

Fix a positive-length observation interval I_obs inside `(0,H]`.
Each ACTUAL row in SFS2 transforms by FCF's exact chart to a
position-independent kinetic row, with the same structural stable
bounds because the physical forecast and horizon are fixed. Apply
NDF to each conservative family separately. The two rows need not
coincide for either conclusion:

- their original-position densities have uniform bounded first
  derivatives at the observation times;
- each puts a uniform positive mass in every fixed open spatial
  ball, by the actual finite-reset tube argument, uniformly over
  the common compact initial-anchor set.

These two uniform properties imply a uniform positive common spatial
mass even for DIFFERENT rows. Otherwise a sequence of density pairs
would have vanishing overlap. A locally uniform converging subsequence
would have two continuous nonnegative limits with full support, by
the uniform ball probabilities. Their open dense positivity sets
intersect in a ball, giving positive overlap there and contradicting
the local uniform convergence. This is precisely the compactness
argument of FCF Section 3; it nowhere requires equality of the two
coefficient rows. Multiplying by the fixed positive p_i preserves
a positive lower bound. Time integration over I_obs preserves it.

Choose a large fixed source velocity radius R after this common-mass
bound, so the two upper-row velocity tails remove less than a fixed
small fraction of it. Let sigma_i be the WEIGHTED time-retaining
original-position occupation on I_obs under P_i, alive_i and with
`|V|<=R`. Removing height/source exits costs in total at most

    H sum_i p_i[P_i(E_(h,i))+P_i(tau_(B,i)<=H)].        (SFS13)

For a fixed receiving velocity ball B separated from `|v|<=R`, set

    b_i(t,x)=Leb{u in B:H_i(t,x,u)<=1-eta_h}.

Every physical receiving intensity under either row is bounded
below by the same positive `c_(R,B)`. Therefore SFS12 implies

    sum_i int b_i(t,x) sigma_i(dt,dx)
                                  <=c_(R,B)^(-1)L_j/eta_h.

Since the fields are the SAME original complementary pair,
`b_0+b_1>=|B|` at every `(t,x)`. Hence

    |sigma_0 wedge sigma_1|
                     <= L_j/[eta_h c_(R,B)|B|].        (SFS14)

This uses only their respective true receivers and source costs;
it needs no common physical row, no old-law occupation comparison,
and no trace on a transformed or displaced spatial point.

## 6. Exact native gate and the frozen comparison

If the two actual histories from SFS8 satisfy

    lim_(alpha down to0) limsup_j D_sep(M_(0,alpha,j),
                                      M_(1,alpha,j))=0, (SFS15)

then SFS10--14 contradict the structural conservative overlap. The
original source-box losses, beta_j and regularization errors vanish
first in j; then `s_j H=O(sqrt(alpha))` vanishes. This is a sufficient
scalar gate toward the unrestricted target, not a claim that it holds.

For completeness, the improvement over a common row is exact at a
FIXED pair of histories. At each `(t,w)` define the signed forecast
moment measures

    a_i(dy)=p_i rho_(i,t)(dy) A_i(t,y,w).

A common row's support action contains `r |a_0+a_1|(R^d)`, whereas
the separate rows' support action contains
`r[|a_0|(R^d)+|a_1|(R^d)]`. The latter is at least the former by
the triangle inequality. Their midpoint actions and B are identical.
Consequently

    D_sep(M_0,M_1)<=D_one(common control on this frozen mixture).
                                                               (SFS16)

This is a control-class comparison on the SAME histories. It is not
an inequality between defects evaluated on the different actual
common-row and separate-row feedback histories. Such an occupation
transfer has not been proved or used.

Separate rows remove cancellation between the original tags. They
do not remove cancellation over hidden velocities WITHIN one tag:
RTO32 already exhibited a one-color frozen obstruction. Nor do they
provide the missing actual time-history estimate in SFS15. The next
task is to use the retained original reserves in SFS7 and honest
near-one source history to bound that single scalar net defect on
these two genuinely constructed laws.
