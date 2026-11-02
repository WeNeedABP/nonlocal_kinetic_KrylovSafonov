# The projected source clock is the canonical reverse predictable compensator

Date: 2026-11-02. Author: /root/entropy_dissipation.
Status: candidate auxiliary theorem; independent audit requested.
This identifies the entire PCA clock and its jump/continuous source sectors.
It does not eliminate its jumps or pay the bounded entropy-remainder gate.

## CRC1. One source, two time directions, and the standard compensator

Use exactly PCA's selected EOS law, its source interval I compactly
contained in (0,T), actual source count N_I, pressure-age clocks D_ell,
and continuous intrinsic projected clocks C_ell. Their definitions and
moment estimates are PCA1--4. The same marked future conditional law
used in SCF5 and RTP is retained.

In reverse time r=T-t use the usual completed right-continuous future
filtration G_r. Let

    J_r=N_I(T)-N_I((T-r)-),          0<=r<=T.

This is the cadlag reversed genuine source count, including a birth
only when it has been crossed in reverse time. It is adapted to G,
nonnegative, increasing, and of class D since J_r<=N_I(T) in Lp for
every finite p. Let P be its unique predictable compensator:

    J-P is a uniformly integrable reverse martingale,
    P is predictable, cadlag, increasing, and P_0=0.       (CRC1)

The needed standard existence/uniqueness theorem is checked in the
primary paper Beiglbock--Schachermayer--Veliyev, *A short proof of the
Doob-Meyer theorem*, arXiv:1012.5292v1 (23 December 2010), Theorem 1.1,
page 1. Its premises are a complete right-continuous filtration and a
cadlag class-D submartingale; all were just verified for J. The source
is [the primary PDF](https://arxiv.org/pdf/1012.5292). No Markov right-
process family or transition-density theorem is used here.

The compensator has every finite moment. To see this directly, use
Phi_L(x)=p integral_0^x min(y,L)^(p-1)dy, p>1. Stieltjes convexity at
postvalues and predictability of P imply

    E Phi_L(P_T)
      <=p E integral min(P_r,L)^(p-1)dP_r
       =p E integral min(P_r,L)^(p-1)dJ_r
      <=p E[min(P_T,L)^(p-1)N_I(T)].

Since min(P_T,L)^p<=Phi_L(P_T), Holder and then monotone convergence
give E P_T^p<=p^p E N_I(T)^p. The bounded predictable integrands make
the compensator equality legal before the moment is known.
Furthermore P has no deterministic-time atom, because
E Delta P_r=E Delta J_r=0 at every deterministic r.

## CRC2. The correct test is the reverse PREmartingale value

Fix H in L2 of the full underlying probability space and let

    M_r=E[H|G_r]

with its reverse cadlag martingale version. Set, in physical time,

    F_H(t)=M_((T-t)-).                                  (CRC2)

This process has physical right-continuous paths with left limits.
It reads only the strict physical future, with the current postphase
recovered by right continuity. Indeed its value is a limit of conditional
expectations at rational reverse times strictly below T-t, corresponding
to physical times strictly above t. It is therefore a legitimate marked-
future functional in SCF, after bounded approximation. It does not reveal
the current source coin prematurely.

This prevalue convention is essential. M_(T-t) itself can include the
current source mark after reverse right-continuous completion. Using that
value at the source would select the wrong optional rather than
predictable pairing. At the continuous approximating clocks, the two
values differ at only countably many times on each path and hence have
the same Stieltjes integral.

## CRC3. Pair any global random variable with the continuous projection

The reverse clock

    Ctilde_ell(r)=C_ell(T)-C_ell(T-r)

is continuous and G-adapted: PCA's increment is a Borel function of the
phase segment on the corresponding physical future interval. It is
therefore reverse predictable. Conditional-expectation duality for an
adapted continuous clock gives

    E[H C_ell(T)] = E integral F_H(t)dC_ell(t).          (CRC3)

One can prove this by sampling the inverse levels of Ctilde_ell and
using the martingale stopped-value identity, then integrating levels.
Doob's L2 inequality and the uniform clock L2 bound justify truncation.

SCF3, with the genuine future-coin extension in SCF5, and PCA's state
projection then give

    E integral F_H dC_ell = E integral F_H dD_ell.       (CRC4)

For bounded F_H this is exactly the same projection/future-kernel step
as PCA8, now with an arbitrary marked-future test. The test need not be
the tail of a projected clock. Unbounded H is handled by bounded H
approximation: Doob and the L2 bounds of C_ell and D_ell<=N_I pay the
error uniformly in ell.

## CRC4. The source layers identify the unique limit without a subsequence

By PCA1--3, every pressure-age layer shrinks in PHYSICAL time to its
own genuine birth, from the right. F_H is physically right-continuous.
Thus pathwise, for bounded H and then in expectation,

    integral F_H(t)dD_ell(t)
                      -> sum_(tau in I) F_H(tau).       (CRC5)

Domination is by N_I(T) sup_r|M_r|, integrable by Doob and the source
count's second moment. The source's own current mark is not inserted
into F_H: CRC5 uses the reverse PREvalue at each reversed count jump.
The compensator pairing consequently yields

    E sum_(tau in I) F_H(tau)
      = E integral M_(r-) dJ_r
      = E integral M_(r-) dP_r
      = E[H P_T].                                     (CRC6)

Combining CRC3--6 proves

    C_ell(T) -> P_T weakly in L2, as ell decreases to zero. (CRC7)

The same argument with the deterministic physical restriction t<=b
gives, for every deterministic b,

    C_ell(b) -> P_T-P_(T-b) weakly in L2.                (CRC8)

There is no endpoint ambiguity in L2 because P and N_I have no
deterministic atoms. Step-function testing and uniform L2 bounds also
give weak convergence in L2(dt dP). Therefore the full family, not only
a chosen PCA subsequence, has the same limit.

Choose its physical cadlag version as

    C_b=P_T-P_((T-b)-).                                (CRC9)

It is forward adapted: at each deterministic b its L2 variable is a
weak limit of forward-adapted C_ell(b), a closed L2 subspace; rational
right approximation and the usual physical filtration then give the
cadlag adapted version. PCA's characteristic and future-increment
identifications therefore apply to this canonical C. In reverse time
its increasing clock is exactly the predictable compensator P.

## CRC5. The ordinary projected age clock gives the same canonical limit

This part does not use pressure. Form the age tag from the SAME restricted
source N_I, let a_h^I be its ordinary state projection, and set
C_h^time(b)=integral_0^b a_h^I(t,Z_t)dt. UNC3 gives uniform L2 moments.
In reverse time, h a_h^I is the conditional exponentially weighted
future increment of J at ordinary dt dP-almost every time, by RTP.
No equality at an isolated information-jump germ is needed or asserted;
CRC10 integrates this statement against ds. Replacing J by P under that conditional
expectation and applying stochastic Fubini yields, for fixed r,

    E[H Ctilde_h^time(r)]
      =E integral_0^T [ integral_0^min(u,r)
          exp(-(u-s)/h) M_s ds/h ] dP_u.               (CRC10)

The inner past average tends to M_(u-) 1_(u<=r), except for the
irrelevant deterministic endpoint atom. It is dominated by sup|M|.
Dominated convergence against dP, using P_T in L2, gives E[H P_r].
Thus these ordinary-time projected age clocks converge weakly to the
SAME canonical physical C in CRC9. This is an independent derivation
of the full-clock uniqueness, not a time-modulus or continuity claim.

## CRC6. Every clock jump equals the entrance atom, and the continuous sector

Now retain JGI's already identified entrance atom m0(t,z) and its actual
event identity Delta C_tau=m0(tau,Z_tau) at genuine source events.
Use the same source/time restriction; the own-source zero-age atom is
unchanged by older labels outside the buffered source interval.

Let check_Z_r=Z_((T-r)-). Its reverse left limit is the physical postphase
Z_(T-r). Therefore the Borel process

    H0_r=m0(T-r,check_Z_(r-))

is reverse predictable. So is Delta P_r, because P is predictable.
JGI's source-event equality and predictable compensation give

    0=E integral |Delta P_r-H0_r| dJ_r
     =E integral |Delta P_r-H0_r| dP_r.                (CRC11)

Localization pays all integrals, using the compensator moments and
0<=m0<=p<=1 on the source characteristic. Extend m0 arbitrarily off
that characteristic, which C does not charge.

On the continuous part of dP, Delta P=0, so H0=0 there. At each positive
P jump, its contribution is Delta P |Delta P-H0|, hence Delta P=H0.
In physical coordinates this proves BOTH statements

    Delta C_t=m0(t,Z_t) at EVERY positive C jump, almost surely;
    m0(t,Z_t)=0 for dC^continuous-almost every t, almost surely. (CRC12)

In particular, writing beta=nu_C=beta_src^I, the exact characteristic
decomposition is

    nu_(C^jump)       =1_(m0>0) beta,
    nu_(C^continuous) =1_(m0=0) beta.                    (CRC13)

This is stronger than identifying only the physical velocity jumps.
It does not assert that theta=m0/p is zero or one.

## CRC7. The continuous-phase remainder has an exact sector description

JGI gives the physical annular jump component J^phys of C with
characteristic theta beta, theta=m0/p, and no other physical-jump
component. Combining that with CRC13 gives

    nu_(jumps of C at continuous phase points)
                         =[1_(m0>0)-theta] beta,
    nu_(continuous part of C)=1_(m0=0) beta.             (CRC14)

Thus on a sector 0<theta<1, the entire source clock is atomic: a theta
fraction of its phase characteristic comes from true physical annular
jumps and the rest from clock jumps with continuous physical phase.
Every such clock jump has the same phase-dependent size m0=p theta.
On theta=0 the canonical clock is continuous; on theta=1 its clock
jumps coincide with the physical annular events on that sector.

At a reverse predictable clock opportunity, Delta P is the conditional
probability of a genuine source count jump. This gives the ordinary
compensator interpretation of the continuous-phase clock jumps: the
predicted opportunity can occur without an actual source birth. The
phase measure formulas above do not require a new path construction.

## CRC8. What remains open

The source atom and clock are now canonically related. No positive or
zero value of theta has been established for an actual whole-graph law.
The continuous sector has no quantitative small-age density bound;
EDR shows that absence of atoms, even an age exponent one, does not pay
the additive-constant entropy gate. On the atomic sector, the full
source logarithm still needs its small-scale or reverse-information
dissipation. All conclusions retain the same actual source/law,
conditional-future premises, and scalar bounded-jump whole-graph scope.

Source checks: PCA80508bd2bfe57a4a20364aa4d33358990e4c7e1e;
SCF00307c95ab64e61b39b086b073024c24a77422eb (especially SCF3 and SCF5);
JGI1f377af301f47e885a6f62f6156351c2dd6d4069; UNC7db234b38106f9b63e3518cd2e4763be7ec3e024.
The primary Doob-Meyer statement above was directly inspected on
2026-11-02; the application here is to the actual reversed count,
not to a guessed reversed generator.
