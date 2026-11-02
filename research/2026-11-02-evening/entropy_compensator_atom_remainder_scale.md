# Every fixed-size reverse source opportunity has only linear entropy cost

Date: 2026-11-02. Author: /root/entropy_dissipation.
Status: candidate consequence of CRC and UNC; independent audit requested.
This extends the fixed-physical-band obstruction to canonical source-clock
jumps occurring with CONTINUOUS physical phase. It is not an entropy closure.

## CAR1. One canonical source clock and fixed-size opportunities

Keep CRC's one actual source, law, source interval, and canonical clock C.
Write beta=nu_C=beta_src^I, and retain the coherent own-source entrance
kernel, atom m0 and trace g_h. Fix epsilon>0 independently of h. Let

    O_epsilon={t:Delta C_t>0 and m0(t,Z_t)>=epsilon}.

CRC12 gives Delta C_t=m0(t,Z_t) at EVERY clock jump. Thus this is a
finite set on each path, with

    #O_epsilon <= C_T/epsilon,

and its count has every finite moment. Its event sampling measure is
exactly

    E sum_(t in O_epsilon) delta_(t,Z_t)
                   =1_(m0>=epsilon) beta/m0.             (CAR1)

The division is only on the displayed positive sector. These are reverse
predictable opportunities; some are actual physical source events and
some have continuous physical phase. No new independent event process
is introduced.

## CAR2. The true posttemporal trace transfers to the clock opportunities

At actual sources SRG gives A_h(t+)=g_h^src(t,Z_t), where the left side
is the canonical physical right temporal germ. That germ is a functional
of the strict physical future. PCA5/SCF identify the complete actual
future kernel of C's inverse-level sampling with the source future
kernel on their equal phase characteristic beta. Consequently the same
germ identity holds C-sampled almost everywhere, including C atoms.
On O_epsilon this identifies the physical RIGHT value as g_h^src.
It does not assign an arbitrary ordinary offgraph posterior value.

Let

    u_h(t)=h A_h(t-),       v_h(t)=h A_h(t+)=h g_h^src(t,Z_t).

The coherent entrance representation gives, on this fixed event measure,

    epsilon<=m0<=v_h<=Q,
    v_h -> m0 in every finite event-Palm Lp.             (CAR2)

Indeed v_h=m0+integral_(age>0) exp(-age/h)dkappa, dominated by Q;
CAR1 and the fixed entrance Q moments pay dominated convergence.

## CAR3. The reverse martingale forces the incoming normalized tag to vanish

Reverse time as in CRC. The normalized posterior satisfies UNC4:

    dY_h=(Y_(h,-)/h)dr+dK_h-dJ_r.

At a canonical clock opportunity, the physical postvalue v_h is the
reverse PREvalue and u_h is the reverse POSTvalue. The finite-variation
drift is continuous in time. The source count J has predictable
compensator P with Delta P=m0 at these opportunities. The martingale
jump has zero conditional expectation at a reverse predictable time.
Thus, equivalently in integrated predictable-jump-graph form,

    E sum_(O_epsilon) u_h
       = E sum_(O_epsilon) (v_h-m0)
       = integral_(m0>=epsilon) (h g_h-m0)/m0 d beta
       ->0.                                           (CAR3)

For completeness, the predictable graph integrand 1_(Delta P>=epsilon)
has only finitely many jumps on each path. Its integral against the
true Lp martingale K_h has mean zero by UNC4--5 and localization; its
integrals against J and P have equal expectations. This proves CAR3
without treating a forward source time as a reverse predictable time.
It is the CLOCK opportunities, already predictable by CRC, that are used.

UNC2 and #O_epsilon<=C_T/epsilon give uniform moments of u_h of every
finite order under the event measure. Interpolation with CAR3 therefore
improves the convergence to

    u_h ->0 in every finite event-Palm Lp.               (CAR4)

## CAR4. Exact linear-age asymptotic at all these information jumps

The complete reverse entropy remainder at such a time is
D_psi(A_h(t-)||A_h(t+)), irrespective of whether the physical phase
jumps. In normalized variables its exact algebra is

    h D_psi(A_h(t-)||A_h(t+))
      =(h+u_h) log[(h+u_h)/(h+v_h)]-u_h+v_h.          (CAR5)

Since v_h>=epsilon, CAR2 and CAR4 imply convergence in probability of
this expression to m0. The logarithm has no unprotected small denominator:
log(h+v_h)>=log epsilon. Uniform event moments of u_h,v_h dominate
u_h log(h+u_h) and u_h log(h+v_h); hence the convergence is in every
finite event-Palm Lp. In particular,

    E sum_(O_epsilon)
       |h D_psi(A_h(t-)||A_h(t+))-m0(t,Z_t)| ->0.       (CAR6)

It follows that the random total remainder on O_epsilon satisfies

    h R_all(O_epsilon)
                   -> sum_(O_epsilon) m0(t,Z_t)
                   = C^jump({m0>=epsilon})            (CAR7)

in L1(P), and in every finite Lp(P). To justify the latter strengthening,
CAR5 is bounded by C_epsilon[1+(sup_t h A_h(t))^2] per opportunity;
the opportunity count and UNC2 have all uniform moments. Interpolation
then applies to the random sums. Taking expectations gives exactly

    h E R_all(O_epsilon) -> beta({m0>=epsilon}).        (CAR8)

## CAR5. Remove genuine sources while retaining rejected/no-event outcomes

At genuine source events in this same sector, the already proved JRS
source remainder limit gives h D_psi(A_pre||g_h)->m0 in source-Palm L1.
The same positive denominator and normalized-sup bound upgrade the
random summed convergence to every finite Lp. Subtracting this source
part from CAR7 gives

    h R_non(O_epsilon)
      -> C^jump({m0>=epsilon})
           -sum_(genuine sources, m0>=epsilon) m0(t,Z_t). (CAR9)

Its expectation is

    lim h E R_non(O_epsilon)
                  = integral_(m0>=epsilon) (1-m0) d beta. (CAR10)

Rejected coins at physical annular jumps and opportunities with no
physical jump remain in this formula. They have not been omitted as
"nonphysical" errors. The limit is nonnegative pathwise, since the
source events form a subset of the clock opportunities on this sector.

## CAR6. Consequence for the remaining entropy payment

For every fixed epsilon, the entire cost in CAR9 is O(1/h), even though
some of its events are reverse-information jumps with continuous phase.
It therefore cannot pay a positive log(1/h)/h source bill. EDR assigns
coefficient one to every positive-atom source phase point, regardless
of how small its fixed m0 is.

Any missing logarithmic payment must therefore survive either shrinking
physical jump bands, clock opportunities whose m0 tends to zero with h,
continuous reverse dissipation, or other information jumps not captured
by a fixed O_epsilon. No interchange of epsilon down to zero with h
down to zero is justified. Nor is a weak limiting measure tested against
the discontinuous Borel sector {m0>=epsilon} without further work.
The original goal remains the additive-constant bound, not merely its
leading logarithmic coefficient.

Dependencies: CRC frozen 5161053d37eb2bb9dba8def98b154da97496bd6f;
UNC7db234b38106f9b63e3518cd2e4763be7ec3e024;
JRS669d0ae0eef7a3a29a5dceaee6cb05fdf376073b;
PCA5, SCF source/future comparison, SRG actual right germs and EAM's
coherent entrance kernel. All use the same actual physical source/law.
