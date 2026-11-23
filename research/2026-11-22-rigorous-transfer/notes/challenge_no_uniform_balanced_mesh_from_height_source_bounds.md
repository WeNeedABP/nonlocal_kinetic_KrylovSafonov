# A prescribed balanced mesh cannot be justified by source and height bounds alone

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **UBM35**.
Status: **complete auxiliary countertest; independent audit requested**.

## 1. Exact claim and scope

Fix `0<sigma<2`, a strict interval `0<lambda<Lambda`, a constant physical
reference rate `0<c<lambda`, and a calendar horizon `T>0`. For every prescribed
physical Poisson mean `0<h<=T` and every `epsilon>0`, there exist:

* a scalar row `a(t,v)` in `[lambda,Lambda]`, smooth in both variables,
  periodic in v, and independent of the jump mark;
* a complete bounded classical height `F(t,v)` with `0<=F<=1`, independent
  of x, satisfying the exact backward source equation

      (partial_t + a(t,v)L)F=0 on [0,T] x R;            (U1)

* the fixed deterministic initial velocity `V_0=0`, with

      F(0,0)<=epsilon;                                (U2)

such that either BPC35's matched-duration or IPB35's independent-duration
law, run with this prescribed physical mean h and without any stopping
except calendar T, satisfies

      E F(T,V_T)>=exp(-1)/3.                           (U3)

Here L is the full symmetric stable generator on the real line,

      Lf(v)=(1/2) int_R delta_w^2 f(v)|w|^(-1-sigma) dw.

Every physical segment of the tested law has the exact generator
`partial_t+v partial_x+cL`. Its pure velocity auxiliary segments freeze
calendar t and X. The choice of admissible residual row, including the
birth-selected minimizing rows in BPC/IPB, is irrelevant to U3. Complete
periodic receivers are retained, and an optional height guard H>1 never
activates. The coefficients and height can depend on the prescribed h.

Consequently there is no uniform error function `r(h)->0`, depending only
on the structural tuple and a fixed global bound `0<=F<=1`, for which

      E F_terminal <= F_initial + C T + r(h)          (U4)

holds for these balanced laws at every prescribed h for every classical
input with original source at most C. The countertest has C=0.

This does **not** contradict the audited BPC35/IPB35 theorems: those
choose h after the complete classical stage and its operator moduli have
been fixed. Nor is it a target counterexample. This is a single bounded
height, without the two native anchored heights and their sharp modulus.
After reversal of calendar time its terminal oscillation is at the
initial boundary of an ordinary scalar parabolic equation.

Ancestry: the actual scalar density cascade is STR35,
`challenge_scalar_stable_terminal_riesz_cascade.md`, exact
`e60a37826454c2715f6f10ff2be2db6ca0f694d0`, independently audited in
`communication_audit_scalar_terminal_riesz_cascade.md`, exact
`eb91b87116917e795442db34baa32b76cecf9b23`.
The present contribution is its smooth one-height realization and the
literal final no-observation event for balanced reference/residual laws.

## 2. A fine periodic payoff with opposite original and reference expectations

Work initially on the unit torus, with normalized Lebesgue measure. Put

      beta=(Lambda-lambda)/(Lambda+lambda),
      gamma=2 lambda Lambda/(lambda+Lambda),
      b_n(v)=1+beta cos(2pi n v),
      a_n(v)=gamma/b_n(v).

Thus `lambda<=a_n<=Lambda`. STR35 proves the following finite statement:
for any N, any tolerance eta>0, and any positive available duration, one
can choose strongly lacunary integer frequencies

      n_j>4 sum_(l<j) n_l

and positive durations so that the actual scalar-row cascade, started
from uniform velocity, has terminal density rho with

      ||rho-f_N||_L1<=eta,
      f_N=product_(j=1)^N [1+beta cos(2pi n_j v)].     (U5)

The sum of the durations can be smaller than any prescribed positive
number. This is a finite product of actual conservative stable
semigroups, not a prescription of an adjoint density.

In addition, all frequencies can be required to be multiples of any
previously fixed integer n0. To see this directly in STR's one-stage
estimate, the final choice of n is arbitrarily large; restrict that
choice to the infinite arithmetic progression `n0 N`. The estimate

      C omega_f(delta) + C ||f||_infinity t delta^(-sigma)
                       + C ||f||_infinity exp(-kappa n^sigma t)

still tends to zero in the stated order with `t=S/n^sigma`. Oddness was
used in STR only for the exact half-measure set and is not needed here.

Let `Q_N=sum_j cos(2pi n_j v)`. The same finite Fourier calculation gives

      E_Leb Q_N=0,               E_Leb Q_N^2=N/2,
      E_fN Q_N=beta N/2,
      Var_fN Q_N=N(1/2-beta^2/4).                     (U6)

Choose a smooth nonincreasing function chi taking values in [0,1], equal
to one on `(-infinity,1/8]` and zero on `[1/4,infinity)`, and put

      psi_N(v)=chi(Q_N(v)/(beta N)).                 (U7)

This is smooth and `1/n0`-periodic. Chebyshev and U6 imply

      E_Leb psi_N >= 1-32/(beta^2 N),
      E_fN psi_N <= 8/(beta^2 N).                    (U8)

Retaining U5, the original scalar cascade therefore gives

      E_original psi_N(V_T) <= 8/(beta^2 N)+eta.      (U9)

Now compare with the constant reference semigroup `P_s^c=exp(scL)`.
The only nonzero Fourier frequencies of psi_N are multiples of n0, and
all Fourier coefficients have absolute value at most one. Hence

      ||P_h^c psi_N-E_Leb psi_N||_infinity
        <= 2 sum_(m>=1) exp[-c c_sigma (2pi n0)^sigma h m^sigma]. (U10)

For a structural sufficiently large lower bound on `h n0^sigma`, the
right side is at most 1/6. Fix such an n0 first. Then take N sufficiently
large that the first bound in U8 is at least 2/3 and U9 is as small as
required. In particular,

      inf_v P_h^c psi_N(v)>=1/2.                    (U11)

The weaker constant 1/3 will leave room for all later tolerances. There
is no conflict between large common n0 and the later arbitrarily large
lacunary frequencies.

Place the entire cascade in the last calendar interval of length h/2,
using constant scalar rate gamma before it. The initial uniform law
remains uniform until the cascade starts. Thus U9 holds at the fixed
horizon T, even though h was prescribed in advance.

## 3. Smooth time transitions and a genuinely classical height

STR's schedule is piecewise constant in time and smooth in velocity. We
now justify a smooth time replacement without losing its endpoint
estimate. All steps here are for one finite N; constants may depend on
its frequencies and durations.

For a positive smooth periodic scalar coefficient bounded away from
zero, the equation `u_s=a(s,v)L u` with smooth periodic initial data has
a smooth-in-v, C1-in-s solution on every finite interval. A direct
regularization argument suffices for the limited claim needed here.
Add `delta partial_vv u`, solve the smooth strictly parabolic periodic
problem, and estimate derivatives. After differentiating m times,
multiply by `(partial_v^m u)/a` and integrate. The principal nonlocal
term is

      int (partial_v^m u)L(partial_v^m u)
          =-||partial_v^m u||_(dot H^(sigma/2))^2.

Every coefficient commutator contains at least one derivative of a,
and its differentiated u has order at most `m+sigma-1`, strictly less
than `m+sigma/2` because sigma<2. Smooth multiplication, interpolation,
and Young's inequality absorb its top seminorm and leave a multiple of
`||u||_H^m^2`. The derivative of the positive weight 1/a and the
regularizing second-order term have the same lower-order bound (and the
latter retains its negative derivative square). Summing derivative
levels gives, uniformly as delta decreases,

      sup_(s<=T)||u(s)||_H^m^2
        + int_0^T ||u(s)||_H^(m+sigma/2)^2 ds
          <= C_(m,a,T)||u(0)||_H^m^2.                (U12)

The harmless zero Fourier mode is included in the right side.
Compactness and the equation give a solution with arbitrarily many
Sobolev derivatives and a continuous time derivative. The maximum
principle gives uniqueness and preserves [0,1]. The same argument with
time-independent a applies separately to each piece of the original
finite cascade. Equivalently, these solutions are the backward
expectations of their smooth scalar stable Markov laws, by Dynkin's
formula. No uniform derivative bound over N is asserted.

Let u_old(t,v) be the piecewise classical backward solution with terminal
psi_N for the piecewise constant schedule a_old. It is continuous across
the finitely many switching times and is C1 in time away from them.
Its smooth spatial derivatives remain bounded on the compact calendar
interval, so

      B_N := sup_(t,v) |L u_old(t,v)| < infinity.    (U13)

Choose a smooth coefficient a_new by interpolating the scalar rows over
arbitrarily short neighborhoods of their switching times. A smooth
convex interpolation stays in [lambda,Lambda], preserves the common
period `1/n0`, and can agree with a_old off a set E of calendar lengths
as small as desired. Extend the constant end stages beyond 0 and T
before making the interpolation if needed.

Apply Dynkin's formula to the continuous piecewise classical u_old along
the new law. There is no time-jump term in u_old. Since
`partial_t u_old+a_old L u_old=0` off the finite switching times,

      |E_new psi_N(V_T)-E_old psi_N(V_T)|
          <= (Lambda-lambda) B_N |E|.               (U14)

This holds for any common initial law, in particular uniform velocity.
Choose |E| so that the error is at most eta. For the smooth new schedule,
set

      F(t,v)=E_new[psi_N(V_T) | V_t=v].              (U15)

The preceding regularity argument gives a complete bounded classical
F satisfying U1, and

      int_0^1 F(0,v) dv <= 8/(beta^2 N)+2eta.         (U16)

Choose N and eta so that this is at most epsilon. Some deterministic
v_* has `F(0,v_*)<=epsilon`. Translate the coefficient, height, and
payoff by v_*; the start is then exactly zero. Translation preserves
all row bounds, the common fine period, and the uniform reference
estimate U11. We henceforth use these translated fields.

All laws and equations above can be lifted periodically to the real
line using the full stable generator. No terminal value or receiving
tail is truncated. The height is independent of x, so its kinetic
transport term is zero.

## 4. The exact event that every prescribed physical mesh misses

Run the BPC or IPB process to calendar T. The physical observation times
form a rate `1/h` Poisson process on the physical calendar. The auxiliary
intervals pause that calendar. There are almost surely finitely many
physical observations before T. Each assigned auxiliary duration is
almost surely finite, so the full construction reaches T almost surely.
There are no spatial or velocity guards here, and F never reaches an
optional height threshold H>1.

The fixed calendar time `t_*=T-h` is almost surely not an observation
time. Thus it is on a physical segment (or is the initial physical
birth if h=T). Conditional on the entire process history upon reaching
t_*, the remaining physical Poisson waiting time is fresh exponential
with mean h. Let E be the event that there is no physical observation
between t_* and T. Then

      P(E | history at t_*)=exp(-1).                (U17)

On E, no auxiliary interval is initiated in that final calendar window.
The motion there is exactly the independent constant-c stable physical
reference for duration h. The event E depends only on the future
physical observation clock, independently of this reference noise.
Therefore, by U11,

      E[psi_N(V_T) 1_E | history at t_*]
         =exp(-1) P_h^c psi_N(V_(t_*))
         >=exp(-1)/2.                               (U18)

Outside E the payoff is nonnegative. Since F(T,.)=psi_N, U3 follows
with room to spare. This argument is unaffected by the residual row
selector, by matched versus independent auxiliary durations, or by the
phase accumulated before t_*. In particular it applies to the precise
birth-selected minimizing libraries used in BPC35 and IPB35.

Finally, take any prescribed sequence h_j decreasing to zero. At its
j-th mesh perform this finite construction with epsilon_j decreasing
to zero. U3 contradicts U4 for every proposed structural r(h)->0.
The classical derivatives and operator moduli necessarily become large
along this sequence; that is exactly the information omitted by U4.

## 5. What this resolves and what remains open

The countertest rules out paying the balanced splitting defect at a
mesh chosen only from the source bound, height bound, structural row
bounds, and time horizon. It validates the order in BPC/IPB: fix the
complete classical stage first, then refine its mesh.

It does not rule out a quantitative mesh choice using additional native
two-field information, nor a way of combining occupation concentration
with multiple scales without demanding a uniform splitting modulus.
The current all-dimensional hyperplane clock test THC35 still requires
concentration at width comparable to `h^(1/sigma)` for the actual chosen
law. Neither a generic weak limit nor U1--U2 supplies that rate.

The exact unrestricted kinetic Holder problem is unresolved here.
