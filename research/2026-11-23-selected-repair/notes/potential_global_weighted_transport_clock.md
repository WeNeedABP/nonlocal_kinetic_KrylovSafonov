# A global spatially weighted transport clock on the actual kinetic law

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **GTC37**.
Status: proved weighted extension of BRC36; independent audit requested.
It does not identify the selected repair with the clock estimated here.

## 1. Statement and exact sources

Let an existing conservative actual relative kinetic process satisfy

    dY_t=W_t dt,
    velocity jump compensator k_t(w)|w|^(-d-sigma)dw dt,
    0<lambda_*<=k_t(w)=k_t(-w)<=Lambda_*,  0<sigma<2.          (T1)

The row may depend predictably on the whole augmented past. There is no
additional continuous martingale or physical velocity drift. Every stable
mark is present. Fix a deterministic terminal `T`, put

    h=T-t, alpha=1+1/sigma, beta_s=1/sigma,
    X=Y/h^alpha, V=W/h^beta_s.

For EVERY `p>1`, the global clock

    a_p(t)=h^(-1)|V_t|(1+|X_t|)^(-p)
          =|W_t|h^(-alpha)(1+|Y_t|h^(-alpha))^(-p)           (T2)

has a uniform conditional occupation bound

    E[ int_S^T a_p(t)dt | F_S ]<=K_p                        (T3)

at every honest starting stop `S<T`. The constant depends only on
`d,sigma,lambda_*,Lambda_*,p`; it is independent of the starting phase,
the remaining duration, any observer cap, and native cap height.
Unlike BRC36's original assertion, T2 contains no fixed spatial tube
or lower velocity threshold. The spatial decay exponent is essential
for this global statement.

Read complete antecedents:

* BRC36, `../../2026-11-21-communication/notes/particle_bounded_recent_ridge_clock_and_potential.md`,
  blob `616ab8553e696b62425563e66f8bc9717fc017f1`; its complete audit
  `../../2026-11-21-communication/audits/current_audit_bounded_recent_ridge_clock.md`,
  blob `18786ce0cf0225a39c3fe1e7847c599dc2d6c717`.
* TPD26, `../../2026-11-16-evening-continuation/notes/root_explicit_actual_terminal_power_and_near_constant_dimension.md`,
  blob `6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`. Its actual predictable-row
  ball estimate is used, not a density assertion. BRC's matching audit
  independently checks this interface against TPD's complete audit
  `721f8252bd7cdc40aab6b7a7a0fb32ac1fce6b46`.

## 2. Track the entire spatial-tube dependence in BRC

For `L>=1`, take

    phi_L(x)=L phi_1(x/L),   r_L=c_0 L,
    chi_L(v)=v/sqrt(r_L^2+v^2),
    Psi_L(X,V)=sum_j phi_L(X_j)chi_L(V_j).                   (T4)

Here `phi_1` is fixed, smooth, bounded and nondecreasing, with derivative
at least one on `[-1,1]` and supported in `[-2,2]`; `c_0>=8alpha` is
fixed. Thus

    ||phi_L||_infinity<=C L,  ||phi_L'||_infinity<=C,
    ||Psi_L||_infinity<=C_d L.                              (T5)

Use the normalized time `d tau=dt/h`. The actual normalized generator
has transport `alpha X+V`, velocity drift `beta_s V`, and the even row
`k_t(h^beta_s zeta)` with the SAME bounds. BRC's one-dimensional
calculation, now keeping every `L` dependence, gives

    G Psi_L >= c_d |V| 1_(|X|<=L, |V|>=C_* L)
                 -C L sum_j <V_j/r_L>^(-sigma),             (T6)

where `C_*=sqrt(d)c_0` and all constants are independent of `L>=1`.

Here is the error bookkeeping. On the support of `phi_L'`, `|x|<=2L`.
If `|v|>=r_L`, the velocity part dominates `alpha x` and gives the
positive `c|v|`. For `|v|<r_L` the potentially negative `alpha x`
term is at most `CL`, paid by the displayed soft velocity weight.
The other transport term costs

    beta_s |phi_L v chi_L'|
              <=C L <v/r_L>^(-sigma),

because `|u|(1+u^2)^(-3/2)<=C<u>^(-sigma)` for `sigma<2`.
The FULL projected stable generator satisfies BRC's bound

    |L_k chi_L(v)|<=C r_L^(-sigma)<v/r_L>^(-sigma).

After multiplication by `phi_L`, its coefficient is
`C L r_L^(-sigma)<=C L` for `L>=1`. This bound includes the small
paired marks and the entire receiving tail. Projecting a general
even `d`-dimensional row onto one velocity coordinate retains evenness
and structural lower/upper bounds, as in BRC; separate coordinate
reflection symmetry is not assumed.

The projected conditional soft clock of BRC is

    E_S int_S^T h^(-1)<W_j/(r_L h^beta_s)>^(-sigma)dt
                             <=C[1+log(1+r_L)].             (T7)

Bounded-corrector Dynkin applied to T6 therefore proves the explicit
version of BRC

    E_S int_S^T h^(-1)|V|1_(|X|<=L, |V|>=C_*L)dt
                                  <=C L(1+log L).          (T8)

Both actual stopped endpoints cost at most `2||Psi_L||`; no terminal
corrector value is assigned. A positive age floor and large phase
localization are removed exactly as in BRC: the negative part is
dominated by T7, the target integrand is nonnegative, and Fatou and
monotone convergence apply. No first velocity moment is needed.

## 3. Sum all tubes with an explicit summable coefficient

First consider the region

    |V|>=2 C_*(1+|X|).                                    (T9)

For `n=0,1,...`, on `2^n<=1+|X|<2^(n+1)` put `L_n=2^(n+1)`.
Then `|X|<=L_n`, and T9 implies `|V|>=C_*L_n`. Also the spatial
weight is at most `2^(-pn)`. Hence the T9 part of T2 is bounded by

    sum_(n>=0) 2^(-pn) h^(-1)|V|
                        1_(|X|<=L_n, |V|>=C_*L_n).         (T10)

Conditional Tonelli and T8 bound its expected future integral by

    C sum_(n>=0) 2^(-(p-1)n)(1+n) < infinity.               (T11)

Thus no untracked dependence on an expanding tube is being suppressed.
For instance this portion is at most a structural constant times
`[1-2^(-(p-1))]^(-2)`.

## 4. Pay the complementary cone by a projected diagonal clock

On the complement of T9,

    |V|(1+|X|)^(-p)<=C_p <V>^(-(p-1)).                     (T12)

To check this, `|V|<2C_*(1+|X|)` implies
`1+|X|>=c(1+|V|)`, after adjusting a fixed constant. Multiply the
resulting inverse power by `|V|<=1+|V|`.

For every `r>0`, TPD's positive projected ball exponent gives

    E_S int_S^T h^(-1)<W_j/h^beta_s>^(-r)dt<=C_r.           (T13)

Here is the necessary extension of BRC's exponent `r=sigma`. Choose
`0<b_0<min(r,b_TPD)`, where `b_TPD>0` is the available projected
terminal-ball power. A dyadic soft-ball sum at elapsed time `t-S`
gives

    E_S <W_j(t)/h^beta_s>^(-r)
        <=C min(1,[h/(t-S)]^(b_0/sigma)).                   (T14)

The initial coordinate may be arbitrary; TPD's estimate is uniform
in it and in the fixed center zero. Put `u=(t-S)/(T-S)`. The integral
in T13 is bounded by

    C int_0^1 (1-u)^(-1)
              min(1,[(1-u)/u]^(b_0/sigma))du<infinity.

This is a stopping-base estimate with a fixed available terminal,
not an anticipating terminal choice. Since `<V>^(-r)<=<V_j>^(-r)`,
T12--T13 with `r=p-1` pay the complementary cone. Together with T11
they prove T3.

## 5. The exponent threshold is sharp for uniform starting phases

At `p=1`, T3 cannot hold uniformly in the starting phase even for a
constant isotropic stable row. This is a clock obstruction, not a
counterexample to the kinetic regularity target.

Take `T=1`, a unit vector `e`, and initial data

    Y_0=-M e,  W_0=M e,
    W_t=M e+L_t,
    Y_t=-M(1-t)e+int_0^t L_s ds,                            (T15)

where `L` is the actual symmetric stable velocity process. There is
a fixed `K>=1` such that the event

    E_K={sup_(0<=t<=1)|L_t|<=K}

has probability at least `1/2`: the cadlag stable path is bounded
on a compact time interval almost surely. On this event, for
`M>=4K` and `h>=2K/M`,

    |W_t|>=M/2,
    |Y_t|<=Mh+K<=3Mh/2,
    h^alpha<=h<=Mh.

For `p=1`, the clock simplifies EXACTLY to

    a_1(t)=|W_t|/(h^alpha+|Y_t|)>=1/(5h).                   (T16)

Therefore

    E int_0^1 a_1(t)dt >=(1/10)log(M/(2K)) -> infinity.    (T17)

The same obstruction applies to `p<1`, whose spatial weight is larger.
For the sharpness family `M` is only a starting velocity/position
parameter; the ellipticity tuple and actual row stay fixed.

## 6. Same-law gray weighting and the precise remaining gate

The independent pair of RTO's ONE fixed source-feasible law has T1
with row bounds `2a,2b`, as proved in GWC37. Thus T3 applies to that
pair on the original calendar, with every physical receiving mark.
Its bounded future potential

    P_(p,t)=E_t int_t^T a_p(s)ds,  0<=P_p<=K_p,
    dP_p=dM-a_p dt,  P_(p,T)=0                              (T18)

is an actual-law potential. This assertion does not add it to the
original capped fields or change the already-selected feedback.

Applying GWC37, `potential_gray_weighted_stopped_clock.md`, frozen blob
`3ae3cb0cb90d78b5b8f84a64a04b5e801043bc72`, gives the same
`K_p (BM/H)[1+log(H/(BM))]` bound for this GLOBAL clock multiplied by
`1-exp(-B D_pair/H)`, when `BM/H<=1`. Its `M` is the original pooled
gray birth plus actual source budget specified there.

The geometry in T2 uses the ACTUAL relative position `Y=X^0-X^1`,
whose derivative is `W`. It is not freely replaceable by a future
ballistic coordinate `Y+theta(T-t)W`, which has additional jump terms
and different transport. Nor does T3 apply automatically to a pair
resampled from a Gaussian posterior at each calendar time. Both
distinctions matter for the selected-current application.

No bound on the actual selected excess repair by this weighted clock
has yet been proved. The result removes BRC's fixed-tube restriction
under an explicit spatial weight and supplies its exact logarithmic
height cost on a legal actual pair. The observer/current domination,
its prior normalization, and all source-completion terms remain open.
