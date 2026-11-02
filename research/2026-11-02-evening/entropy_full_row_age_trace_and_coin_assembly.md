# One receiving age trace and exact full-row source-coin entropy assembly

Date: 2026-11-02. Author: /root/entropy_dissipation.
Status: complete auxiliary candidate; independent reconstruction requested.
The logarithmic dissipation gate is retained.

## FAT1. One actual selected law, one age, and all physical marks

Keep the SAME EOS-selected scalar bounded-jump whole-graph law used in
ASP/RBE/FPE, with its state-only actual feedback row k, and its genuine
independently thinned annular source. The only selection property used
below is EOS7--8's actual stopped-future independence, with the honest
independent initial randomization and source coins retained in the past.
This is also the property established by EPM in its own selected-law scope;
no replacement by a different EPM law is being made here.

Fix h>0 and c=1/h. Let

    T_h(t)=c sum_(source times s<=t) exp[-c(t-s)],
    a_h(t,z)=E[T_h(t)|Z_t=z] at ordinary times.

Let A_h be the physical-RIGHT cadlag version supplied by RTP/FPE. It is
forward adapted, agrees with a_h(t,Z_t) dt dP-almost everywhere, and has
every finite fixed-h supremum moment.
Choose the outer deterministic horizon T among RBE's admissible endpoints,
so A_h(T)=a_h(T,Z_T) in the actual endpoint version. Interior identities
use admissible buffered endpoints, or equivalently their explicit faces.

Write the source intensity as

    j_A(w)nu(dw),   p_A(t,z,w)=j_A(w)/k(t,z,w),

with j_A supported in the fixed annulus, 0<=p_A<=1, and
integral j_A nu=lambda. Thus p_A is the actual independent thinning
probability of a physical mark at that prephase. The notation also
allows a fixed positive mark density j_A within the annulus.

There is ONE nonnegative Borel receiving trace gamma_h(t,z) such that

    gamma_h=a_h                        dt mu_t-almost everywhere,
    A_h(t)=gamma_h(t,Z_t)               at EVERY physical jump,
    A_h(t-)=a_h(t,Z_(t-))               at EVERY physical jump.       (FAT1)

All physical nonzero marks are included simultaneously. At genuine
annular source times, gamma_h is exactly the previously paid
g_h^src. It is NOT the actual postlabel mean a_h+c, nor its coin average
a_h+c p_A.

## FAT2. Proof of the all-physical-mark version

Use the same all-time germ argument as CRP, now with the fixed-h age.
For t<T define

    F_h(t,z_path)=lim_n ell_n(t)^(-1)
                  integral_t^(t+ell_n(t)) a_h(s,z_s)ds,
    ell_n(t)=min(1/n,T-t),

and set an arbitrary value when the limit does not exist. Put
F_h(T,z_path)=a_h(T,z_T), using the admissible endpoint just specified.
The dt dP identity and Fubini give a single
probability-one set on which the integrals of a_h(s,Z_s) and A_h(s)
agree over ALL intervals. Cadlag right continuity then gives

    F_h(t,Z)=A_h(t) for EVERY t on that same path.                  (FAT2)

No deterministic-time exceptional set is evaluated at a random source.

Let omega0(w)=min(1,|w|^2) and use the actual increasing jump clock

    A0_t=sum_(0<s<=t) omega0(Delta V_s).

The bounded-jump stable upper bound gives finite second moment of A0_T.
Mix just TWO actual stopping experiments using one independent initial
choice: an independent uniform ordinary time, and the inverse level
of A0 at an independent exponential level E. Retain the choice, level,
and reached flag in the stopping-time past.

EOS's stopped-future property applies to this ONE mixed experiment.
The common future functional F_h at its stopping time is also the
past-measurable variable A_h(tau). Therefore its conditional expectation
given the stopped phase is A_h(tau) itself. A Borel kernel integral defines
gamma_h on the mixed birth support. Unbounded F_h is legitimate by
nonnegative truncation and fixed-h supremum domination.

The ordinary-time branch gives gamma_h=a_h dt mu. On the inverse-level
branch, multiply by exp(E) times the reached flag and integrate in E.
The error is integrable because

    E[A0_T sup_t A_h(t)]<infinity

by Cauchy--Schwarz. It follows that

    E sum_t omega0(Delta V_t)
                   |A_h(t)-gamma_h(t,Z_t)|=0.

Since omega0 is positive at every physical nonzero mark, this is the
second statement in FAT1. No reverse source compensator is needed for
this trace construction; a third clock branch is needed only for CRP's
additional marked-compensator color conclusion.

Finally the predictable prephase process a_h(t,Z_(t-)) agrees dt dP with
A_h(t-). Forward compensation on finite annuli, and countable exhaustion,
gives the last statement in FAT1 at every actual physical jump.
The old source-germ identity RBE1 identifies gamma_h with g_h^src on the
genuine source measure.

## FAT3. The full physical-jump entropy cost is now one row integral

Let Phi be convex C2 on [0,infinity), with bounded second derivative and
at most quadratic growth, and use the same Bregman convention as RBE.
At EVERY physical jump, the full reverse jump remainder is

    D_Phi(a_h(t,Z_pre) || gamma_h(t,Z_post)).

The whole simultaneous reverse-martingale jump is included. Forward
compensation and FAT1 give the exact physical-jump contribution

    E R_Phi,phys(I)
      =integral_I dt integral mu_t(dz) integral k(t,z,w)
           D_Phi(a_h(t,z)||gamma_h(t,z+(0,w))) nu(dw).               (FAT3)

This is an equality in the original row. It does not evaluate an arbitrary
ordinary version at a receiving phase.

Define R_Phi,rest to be the continuous reverse remainder together with
reverse information jumps at times having NO physical velocity jump.
It is nonnegative, and

    R_Phi,all=R_Phi,phys+R_Phi,rest.

Fixed-h integrability is exactly the RBE/FPE moment payment. On finite
annular truncations FAT3 is ordinary compensation; monotone convergence
of the nonnegative Bregman costs removes the physical small-mark cutoff.
The limit is taken at FIXED h. No uniform h-cutoff exchange is asserted.

## FAT4. Assemble accepted and rejected source coins before estimating

Let C_h^Phi be RBE's actual signed base current, including both entropy
faces. RBE9 and the full physical-jump decomposition give

 C_h^Phi(I)
   = integral_I dt mu_t(dz) integral
       { c j_A(w)[Phi'(gamma_h(post))-Phi'(a_h)]
                         -k D_Phi(a_h||gamma_h(post)) }nu(dw)
       -E R_Phi,rest(I).                                        (FAT4)

The source-coin indicator has been compensated using its actual
probability p_A=j_A/k. The receiving trace is the same at accepted and
rejected physical marks, by the mixed-rule construction.

For arbitrary a,g>=0 and p in [0,1], exact scalar algebra gives

    cp[Phi'(g)-Phi'(a)]-D_Phi(a||g)
       =D_Phi(a+cp||a)-D_Phi(a+cp||g).                          (FAT5)

Consequently the sharper FULL-ROW identity is

 C_h^Phi(I)
   = integral_I dt mu_t(dz) integral k(t,z,w)
       [D_Phi(a_h+c p_A||a_h)
        -D_Phi(a_h+c p_A||gamma_h(post))]nu(dw)
        -E R_Phi,rest(I).                                      (FAT6)

The positive term is supported on the one fixed source annulus. Outside
that annulus p_A=0 and the integrand is simply
-k D_Phi(a_h||gamma_h(post)). Thus all physical small-jump costs remain
with their correct favorable sign.

One can also verify the coin aggregation directly:

 p D_Phi(a+c||g)+(1-p)D_Phi(a||g)
   =D_Phi(a+cp||g)
       +p Phi(a+c)+(1-p)Phi(a)-Phi(a+cp).

The last term is the convex variance of the actual source coin. Its
identical contribution to the baseline source gain cancels in FAT6.
No fictitious replacement of the random actual postlabel by its mean
has been made.

## FAT5. What the new formulation improves, and what it does not

For psi(a)=(1+a)log(1+a)-a, FAT6 gives the pointwise optimal source gain

    k D_psi(a+c p_A||a),

whose maximum as a function of the receiving trace occurs at

    gamma_h(post)=a_h+c p_A.                                  (FAT7)

This is the correct row-level optimizer after both accepted and rejected
coins are included. RBE's earlier source-event optimizer a_h+c optimized
only the accepted source term before paying rejected physical events.

The elementary bound

    k D_psi(a+c p_A||a)
       <=c j_A log(1+c p_A/(1+a))

still has leading order c j_A log c. Thus the improvement of the optimizer
does not by itself remove the critical logarithm.

The theta=1 calibration is particularly clear. On a source sector where
JGI gives h gamma_h ->p_A, the leading receiving value has exactly the
scale of FAT7. At fixed positive atom size, no logarithmic projection gap
is forced. CAR separately identifies the finite 1/h payment of fixed-size
clock opportunities. The still-needed contribution must come from
sufficiently small physical jumps, shrinking clock atoms, continuous
reverse dissipation, or other information jumps, with the additive
constant paid after the physical cutoff limit.

FAT6 is therefore an exact reformulation of the remaining source-
sensitive task on one actual law. It supplies a legal common receiving
field and retains the entire original row; it does not prove

    h E R_non >= integral log(1+g_h^src)d beta_src - C.

Neither normalized leading-order cancellation nor the algebraic
source-coin optimization is substituted for that estimate.

## FAT6. Source dependencies and scope

- RBE, frozen 5007e48bfa7d942b4b23831442a2ebb1693fe592:
  fixed-h reverse dynamics, Bregman orientation, signed current and faces.
- FPE, frozen 2e4c173f72fdad9b71a21afb867c032fc7fa156b:
  physical-right adaptation and full-phase convention.
- SCF1, frozen 00307c95ab64e61b39b086b073024c24a77422eb:
  EOS actual-stopping future independence and same-filtration qualification.
- CRP, frozen cbd4848fdb39c43531bd92e4050d6742d4954710:
  the all-time future germ and one mixed sampling rule; FAT2 proves the
  fixed-h unbounded-age extension with its own moment domination.
- JGI and CAR for the stated theta=1/fixed-atom interpretation only.

All fields, coins, clocks and remainders above belong to the original
selected law. Only auxiliary same-law entropy identities are claimed.
