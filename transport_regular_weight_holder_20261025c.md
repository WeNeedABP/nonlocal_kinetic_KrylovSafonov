# Transport-regular invariant weights: a moving-weight Holder candidate

Date: 2026-10-25. Author: `/root/radial_physical_entropy`, using `/root`'s
positive-envelope gain and the audited BAH/CIW/PEG ingredients.
Status: complete new proper-subclass candidate; independent audit requested.
The moving-weight existence/comparison details below are new obligations
for that audit, not silently imported from the fixed-weight theorem.

## TRW1. Additional hypothesis and conclusion

Use the exact target, with sigma=2s. Assume there are measurable extensions
of K and q to the whole phase space for t in an open interval containing
[0,1], agreeing with the original kernel on every original row, such that

    K is increment-even and lambda nu<=K<=Lambda nu,
    1<=q(t,x,v)<=kappa,
    integral q(t,x,v)L_(t,x)phi(v)dv=0
                         for every compact smooth phi,    (TRW1.1)
    B:=Tq belongs to L-infinity, ||B||_infinity<=M.         (TRW1.2)

The invariance identity holds for almost every (t,x), and Tq is a
distributional derivative. These are genuine additional global extension
hypotheses. No derivative of q separately in x,v, or t is assumed.

Then the exact target-shaped Holder estimate holds with constants depending
only on d,s,lambda,Lambda,kappa,M. The same statement with M=0 includes
arbitrary bounded measurable transported weights

    q(t,x,v)=q0(x-tv,v),   1<=q0<=kappa.

For example, take L=q^(-1)L_0 with a globally balanced increment-even stable
L_0. This gives many weights rough in position and velocity which are not
covered by the common fixed-velocity weight theorem. The ellipticity
constants of L are adjusted by kappa. The general target supplies neither
TRW1.1 nor TRW1.2 and is not resolved by this candidate.

## TRW2. Pointwise forms and the moving weighted energy

At each (t,x), let E_q(f,g)=-integral q(Lf)g. CIW2 applies pointwise:

    |E_q(f,g)|<=C ||f||_(H^s)||g||_(H^s),
    E_q(f,f)>=c ||f||_(dot H^s)^2,                        (TRW2.1)

uniformly with constants depending only on d,s,lambda,Lambda,kappa.
For a sufficiently regular F, the exact weighted energy identity for
(T-L)F=H0 is

    (1/2)d_t integral qF^2 + integral_x E_q(F,F)
            =integral q H0 F +(1/2)integral B F^2.         (TRW2.2)

Thus B is lower order. This formal identity is rigorously supplied by the
regularized construction below; it is not justified merely by multiplying
an arbitrary weak solution by a rough weight.

## TRW3. Regularized exact comparison solutions

Let G>=0 be a compactly supported truncation of a classical local solution,
extended by zero in phase space, satisfying the weighted weak inequality

    qTG-qLG<=qH0,     H0>=0 in L2,

with G in L2_t(H_x^1 intersect L_x^2H_v^s) and an L2 initial value G(a).
The cutoff truncations used in BAH4 have exactly this regularity on each
compact cylinder: the original f is locally C1 in x and C2 in v.

For epsilon>0, solve the regularized equation with the same initial data,

    q T F_epsilon=q L F_epsilon+qH0
                         +epsilon div_x(q grad_x F_epsilon). (TRW3.1)

The x regularization is in weighted divergence form; writing q Delta_x F
would incorrectly differentiate a rough q when integrating by parts.

Here is a precise variational construction. First restrict velocities to
B_n with zero exterior values, with n large enough to contain supp G.
Use free-transport coordinates y=x-tv, writing
F_tilde(t,y,v)=F(t,y+tv,v) and q_tilde similarly. Then

    partial_t q_tilde=B_tilde in L-infinity.

After selecting its absolutely continuous representative along almost every
characteristic, multiplication Q(t) by q_tilde(t) is a uniformly positive
Lipschitz family of bounded operators on H=L2_(y,v). Use the fixed space

    V=H_y^1 intersect L_y^2 H_(0,v)^s(B_n).

The transformed diffusion form is E_q applied to the inverse-transported
functions. It is bounded on V, since translating y by t(v'-v) bounds its
velocity fractional increments by the V norm on a bounded time interval.
Its positive diagonal plus epsilon integral q_tilde|grad_y F_tilde|^2 is
coercive on V up to an epsilon-dependent L2 term: use

    ||D_v^s F_tilde||_2
       <=C[||D_v^s F||_2+|t|^s||D_y^s F_tilde||_2]

and interpolate H_y^s between L2 and H_y^1. The epsilon-dependent Garding
constant is harmless for existence. The actual energy estimate below uses
the positive untransformed form and stays uniform in epsilon.

Finite Galerkin systems in V have Lipschitz positive mass matrices
M_ij(t)=integral q_tilde psi_i psi_j, with
M'_ij=integral B_tilde psi_i psi_j. They solve

    M(t)c'(t)+A_epsilon(t)c(t)=source(t).

Measurable bounded coefficient forms and the energy estimate give the
variational solution by weak compactness. The time-dependent mass rule
needed for this passage and for comparison has an elementary justification:
for u0,u1 and positive Q0,Q1,

    <Q1u1-Q0u0,u1+u0>
      =<Q1u1,u1>-<Q0u0,u0>+<(Q1-Q0)u1,u0>.

Apply this to time difference quotients. Translations converge strongly in
L2_t V, the derivative of Qu belongs to L2_t V', and Q is Lipschitz on H.
It follows that

    <partial_t(Qu),u>
       =(1/2)partial_t <Qu,u>+(1/2)<Q'u,u>

distributionally in time. No assumption that multiplication by q maps
H^s into itself is used.

Testing TRW3.1 gives, uniformly in n,epsilon,

    sup_t||F_epsilon(t)||_2^2
       +||F_epsilon||_(L2_(t,x)H_v^s)^2
       +epsilon||grad_xF_epsilon||_2^2
          <=C_M[||G(a)||_2^2+||H0||_2^2].                (TRW3.2)

The right side of the energy identity includes (1/2)integral B F^2,
controlled by Gronwall. The transformed mass rule and the inequality
E_q(W,W_+)>=E_q(W_+,W_+) justify the positive-part tests. In particular
F_epsilon>=0.

## TRW4. Comparing with the classical truncation before removing viscosity

Set W=G-F_epsilon, first in the bounded-velocity problem. Its initial value
is zero and its subsolution inequality contains the forcing

    -epsilon div_x(q grad_x G)

after the regularized diffusion is placed on the left. Test by W_+. The
mass rule, positivity, and Young's inequality give

    sup_t||W_+(t)||_2^2
       <=C_M epsilon ||grad_x G||_2^2.                   (TRW4.1)

The omitted nonnegative velocity energy and half the x-viscosity energy
may be retained. Although ||grad_xG||_2 is not uniformly controlled by the
target norms, it is finite for each compact classical truncation; therefore
the right side tends to zero. This is the reason no general comparison
theorem for arbitrary epsilon=0 rough moving-weight solutions is needed.

Pass along n->infinity and epsilon->0 using TRW3.2. The form passes weakly
against compact tests by TRW2.1, and the viscosity term tends to zero by
its energy factor. The resulting nonnegative F dominates G by TRW4.1 and
satisfies the exact equality

    T(qF)=qLF+qH0+B F=:H.                                (TRW4.2)

The source H belongs to L2_(t,x)H_v^(-s), with norm bounded by the square
root of the right side of TRW3.2. The pairings of qF_epsilon with compact
smooth tests are uniformly W_t^(1,2), using the equation and the viscosity
energy bound. Consequently the limit has weak L2 endpoint traces, with
the same bound; its initial trace is G(a) in the weighted sense and is
strong by the initial energy inequality. These are the endpoint hypotheses
needed by PEG. Also qF is in L-infinity_t L2, by q<=kappa.

## TRW5. Positive-envelope gain and De Giorgi iteration

Apply PEG with f=F and g=qF. Positivity gives 0<=F<=qF, and every equation,
energy, and trace hypothesis has now been supplied. Therefore for some
structural p>2 and every fixed finite velocity ball B_R,

    ||G||_(Lp((a,b)xR_x^dxB_R))^2
       <=||F||_(Lp((a,b)xR_x^dxB_R))^2
       <=C_R[||G(a)||_2^2+||H0||_2^2].                  (TRW5.1)

For the cutoff truncation G=(u+phi-1)_+ with 0<=u<=1, the pointwise smooth
convex inequality gives qTG-qLG<=qH0 with
H0=C delta^(-2)1_(G>0). Its weighted weak version follows by directly
integrating the smooth convex approximations against q, using Tq=B in the
transport integration. It does not multiply a preexisting singular defect
measure by an arbitrary representative of q. The approximations and G have
the H_x^1 and H_v^s regularity used in TRW3--4.

Thus TRW5.1 supplies the local Lp estimate in BAH4.2. Its same numerical
iteration gives the first De Giorgi measure-to-pointwise conclusion.
The outgoing corrected barrier from BAH5 is unchanged. Its comparison with
the original classical supersolution follows from the classical maximum
principle, or from the same regularized comparison with compact positive
parts. BAH6's propagation, covering and oscillation steps therefore apply.

## TRW6. Scaling and exact target interface

Under a kinetic scale r and translation, q_r is q at the transformed point,
so 1<=q_r<=kappa, its fiberwise invariance persists, and

    Tq_r=r^sigma (Tq) at the transformed point.

Consequently contractions preserve the bound M. As in BDH4, the bounded
expansions needed by the unit-scale propagation argument increase M by at
most a fixed geometric factor. Subsequent oscillation scales contract.
All Holder constants may therefore depend only on the displayed structural
parameters and M. Compact-cylinder localization, classical weak testing,
essential norms, and Euclidean exponent conversion are those already
checked in BAH7.

The global extension in TRW1 is deliberately explicit. No assertion is made
that arbitrary local target kernels or their invariant measures can be
extended while preserving these properties. Even a validated TRW theorem
would leave arbitrary target kernels, with no controlled invariant weight,
outside its scope.
