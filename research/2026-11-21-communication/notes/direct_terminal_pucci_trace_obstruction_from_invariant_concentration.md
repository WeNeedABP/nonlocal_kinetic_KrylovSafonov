# TPT36 — Uniform terminal Pucci trace bounds fail, even at zero source

21 November 2026. Author: `/root/direct_proof`.

**STATUS:** auxiliary method obstruction, derived from the audited IM2
concentration and its elementary uniform-reset coupling. Independent audit
requested. This concerns a fixed terminal slice of a nonnegative backward
supersolution. It does **not** disprove a native spacetime Gamma-liminf
trace theorem, two-sided temporal continuation, or the exact target.

The distinction matters for the focal-height route: a finite-strip time
compensation removes its bounded source, and the clock
`d theta=|F-t|^sigma dt` removes the scalar degeneracy. Neither operation
permits a uniform terminal spatial L^epsilon weak-Harnack estimate. The
counterexample below already has zero source, a true full stable row,
and a literal kinetic forecast lift on the interval ending at F.

## 1. Exact inherited input

Fix `0<sigma<2` and `0<lambda<Lambda`, in dimension one. IM2 provides,
for each sufficiently large N, a finite-shell, smooth-in-source periodic
coefficient `b_N(y,w)` with increment evenness and these same stable
bounds. On the circle of period `2 pi`, its invariant probability pi_N
and the smooth mean-cosine function S_N satisfy, for one fixed m>0,

    pi_N{S_N<=m/2}<=C/N,
    H{S_N>m/4}<=C/N,                              (TPT1)

where H is normalized Haar probability. The second inequality follows
directly from Haar orthogonality, `integral S_N^2 dH=1/(2N)`.

There is a uniform reset coupling, at rate gamma>0 independent of N and
its frequencies, so the circle semigroup obeys

    sup_y ||P_s^N(y,.)-pi_N||_TV<=exp(-gamma s).   (TPT2)

Here TV is the sup-event convention. The reset uses a common uniform
destination; no conditioning on accepted residual jumps is involved.

These facts are proved in:

- `research/legacy-root/notes/undated/invariant_measure_probe.md`,
  blob `f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676`, Section 2 and IM2.
- `research/2026-11-03-window/alternative_common_start_phase_density_obstruction.md`,
  blob `bea4f5ad4d49885a09fdae9fb51b3c94de65084d`, CSI3.

Both exact files were read. The IM frequency lists may depend on N; no
single nested limiting kernel is being asserted here.

## 2. Smooth terminal data and small earlier values

Choose one smooth function `chi:R->[0,1]` equal to 1 on
`(-infinity,m/4]` and to 0 on `[m/2,infinity)`. Set

    g_N(y)=sqrt(N) chi(S_N(y)).                    (TPT3)

Then

    0<=g_N<=sqrt(N),
    integral g_N dpi_N<=C/sqrt(N),
    H{g_N=sqrt(N)}>=1-C/N.                        (TPT4)

Dilate the full row, and hence its circle period, by a number ell_N>0:

    L_N^ell phi(y)
      =integral [phi(y+w)-phi(y)]
          b_N(y/ell_N,w/ell_N) |w|^(-1-sigma) dw. (TPT5)

The increment-even bounds remain exactly lambda and Lambda. Under
`y=ell_N z`, the circle process is the original process sped up by
`ell_N^(-sigma)`; therefore its reset rate is
`gamma ell_N^(-sigma)`.

Fix a terminal time T and any earlier age a>0. Choose

    ell_N=min(1,[gamma a/(2 log N)]^(1/sigma)),
    G_N(y)=g_N(y/ell_N),
    u_N(t,y)=P_(T-t)^(N,ell_N) G_N(y), t<=T.       (TPT6)

The semigroup is the real full-row semigroup evaluated on periodic
data. For every finite N, its finite-shell construction preserves
smooth periodic functions; thus u_N is a classical bounded solution,
with its own finite bound sqrt(N), of

    partial_t u_N+L_N^ell u_N=0,
    u_N(T,.)=G_N.                                (TPT7)

In particular, if `P^-` denotes the infimum of all increment-even
stable generators with the fixed bounds,

    partial_t u_N+P^-u_N<=0.                      (TPT8)

By (TPT2), (TPT4), and the choice of ell_N, uniformly over every starting
point y and every `t<=T-a`,

    0<=u_N(t,y)<=C/sqrt(N)+sqrt(N) N^(-2)
                 <=C'/sqrt(N).                    (TPT9)

The TV estimate for the nonnegative bounded test G_N follows by the
layer-cake formula, so no factor convention is hidden in (TPT9).

On any fixed nondegenerate bounded interval I, period counting and
(TPT4) give

    |{y in I:G_N(y)=sqrt(N)}|
        >=|I|-C(|I|+1)/N.                         (TPT10)

Consequently, for **every** epsilon>0,

    integral_I u_N(T,y)^epsilon dy
       >=[|I|-C(|I|+1)/N] N^(epsilon/2)
       ->infinity.                               (TPT11)

Thus no estimate of the form

    ||u(T,.)||_(L^epsilon(I))
          <=C [an earlier point value or earlier supremum]

with parameter-only C and epsilon>0 can hold for all nonnegative
backward Pucci supersolutions in this class. Even adding a fixed finite
constant to the right side does not repair the assertion. The source
in this example is identically zero.

## 3. Exact degenerate clock and kinetic forecast realization

Fix a focal time F and a physical age delta>0. Put

    tau=F-t,
    Theta(t)=tau^(1+sigma)/(1+sigma), t<=F.

Repeat (TPT6) with `a=Theta(F-delta)` and define

    m_N(t,y)=P_(Theta(t))^(N,ell_N)G_N(y).

It solves exactly

    partial_t m_N+tau^sigma L_N^ell m_N=0,         (TPT12)

with the same small global bound at every `t<=F-delta` and the same
large spatial L^epsilon trace at t=F.

Now define on real kinetic phase space

    h_N(t,x,v)=m_N(t,x+tau v),

and use the original full physical row

    k_N(t,x,v,w)
        =b_N((x+tau v)/ell_N,tau w/ell_N), t<F.    (TPT13)

Every physical row remains increment even and in [lambda,Lambda].
The literal transport cancellation and the change of receiving mark
`z=tau w` give

    (partial_t+v partial_x)h_N
                  =(partial_t m_N)(t,x+tau v),
    L_(k_N) h_N=tau^sigma
                  (L_N^ell m_N)(t,x+tau v).

Hence

    (partial_t+v partial_x+L_(k_N))h_N=0.          (TPT14)

This is the auxiliary native-height orientation, with a plus generator.
All physical receiving velocities and tails are retained. At t=F,
`h_N=G_N(x)` is independent of v; one may define any admissible row
there, and the endpoint identity still holds by the vanishing collision
term and the one-sided time derivative. The finite-N functions have
all classical derivatives needed on the closed interval from the left.

For any fixed nonnegative coercive velocity penalty P with minimum 0,
the forecast infimum has the exact value

    inf_v [h_N(t,y-tau v,v)+P(v)]=m_N(t,y).        (TPT15)

In particular, choosing a smooth `P(v)` growing as `|v|^p`,
`0<p<sigma`, fits the full-tail-safe focal-envelope convention. No
large-velocity minimizer is responsible for this counterexample.

## 4. What is, and is not, obstructed

The calculation blocks a **uniform finite-N terminal integral bound**
for the scalar forecast envelope, even under an exact full-row kinetic
realization up to the focal endpoint and after exact source removal.
It also blocks an argument that invokes the ordinary nonlocal
weak-Harnack theorem as if it directly supplied that terminal estimate.

It does not give the two segregated native colors needed for the target.
It does not extend the same nonnegative zero-source construction through
a fixed interval after F. It does not establish a singular limiting
terminal law, nor a terminal infinite-height native Gamma-limit.

Most importantly, a spacetime Gamma-liminf is allowed to approach F
through N-dependent earlier times. Thin terminal layers may disappear
under that operation. Therefore (TPT11) cannot be used to declare the
EPI/HSP native focal-diagonal problem impossible. A possible positive
argument must use that spacetime compactness, actual continuation beyond
the focal time, common-native receiving constraints, or another extra
feature absent from a single terminal trace estimate.

**Next mathematical obligation:** derive a two-focus or two-sided
temporal estimate that uses the same native field and true receivers,
with every focus-change derivative and source budget explicitly paid.
