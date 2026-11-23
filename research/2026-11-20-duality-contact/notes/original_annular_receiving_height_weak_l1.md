# RHT35 — Original receiving heights are weak L1 on finite mark channels

20 November 2026. Author: `/root/original_law`.
**Auxiliary original-law estimate; independent audit requested.**
The unrestricted target remains open.

The original nonnegative height source, rather than a reassigned contact
law or a changed observer, pays the entrance estimate below. Its main
use is uniform tightness of the ACTUAL receiving height without an
additional height stop. It does not provide a first receiving-height
moment or a crossing stopping-time trace.

Prior-source search and complete reads:

- PH34, `duality_power_height_native_entropy.md`,
  `d5609347bbddf7baef85ad219a5af987d42c9116`;
- GOT34, `mollification_global_own_height_tail_selector.md`,
  `083ad87e3b54e5e919023d5fbe7c5ce364a01a7a`;
- SP34, `challenge_base_frame_receiving_spatial_purification.md`,
  `5e6f7b056acabb79857de0c6b72867fdec6d4d52`;
- JOC34, `challenge_actual_jump_occupation_compactness_and_contact.md`,
  `caa7e70b251666cd3386f5acb97bc6f6c1a44b48`;
- BHK34, `challenge_birth_only_fixed_height_killing.md`,
  `12a99e9e49592da80ef95efef7a9c12ddb7b2327`.

Exact copies are in `../provenance/original_sources/`. These notes retain
different source, observer, controlled-law, or physical-tail scopes.
None of the five inspected versions states the particular original
receiving-height weak-L1 estimate proved here. This is a limited prior
check, not a claim to have excluded every equivalent earlier lemma.

## R1. The given original height and law

Let Z=(X,V) be a GIVEN kinetic jump law, with `X'=epsilon_0 V`, no
additional continuous velocity diffusion, and the actual predictable
even compensator

    k(t,Z_(t-),w) nu(dw)dt,
    nu(dw)=|w|^(-d-sigma)dw,
    0<lambda<=k<=Lambda,       0<sigma<2.                 (R1)

The argument also allows a predictable history-dependent row if the
following source inequality is valid for that same row. Let F>=0 be a
finite-stage original classical height, including its full receiving
extension. Before a genuine source-box/time stop tau<=T, assume

    (D+L_k)F<=A-B,          A>=0, B>=0.                  (R2)

Use the usual finite-stage localization/receiver integrability to justify
the original stopped jump formula. The true jump-exit value is retained.
In particular

    E F(t wedge tau,Z_(t wedge tau))<=Q,
    E integral_0^tau B(s,Z_s)ds<=Q,
    Q:=E F(0,Z_0)+AT.                                   (R3)

There is NO additional stop at a prescribed height level. The actual law
is not changed when the threshold below is varied.

Let A_mark be a Borel mark set of finite stable mass, and write

    beta_A:=Lambda nu(A_mark),
    N_A(E):=E integral_0^tau integral_(A_mark)
          1_E(t,Z_(t-),w) k(t,Z_(t-),w)nu(dw)dt.         (R4)

Examples are a finite annulus and the entire set `|w|>=eta` for fixed
eta>0. N_A retains every receiver, including a genuine exit.

## R2. Concave truncation pays a real receiving entrance

Choose one smooth nondecreasing concave function phi on `[0,infinity)`
with

    phi(s)=s for s<=1/4,
    0<=phi'<=1,
    phi(s)<=1/2 for every s,
    phi constant for s>=1.                              (R5)

Such a function is obtained by integrating a smooth nonincreasing slope
equal to one up to 1/4 and zero before 1/2. For R>0 set
`phi_R(s)=R phi(s/R)`. Its positive concavity remainder is

    D_R(y,x)=phi_R(x)+phi_R'(x)(y-x)-phi_R(y)>=0.         (R6)

The exact full-row chain identity gives

    (D+L_k)phi_R(F)
       =phi_R'(F)(D+L_k)F
          -integral D_R(F_recv,F_source) k nu
       <=A-integral D_R(F_recv,F_source) k nu.          (R7)

Small marks use the ordinary compensated second-order formula; the
full positive remainder is retained. The original row is never moved
to a different source. Nonnegativity of the terminal phi_R and
`phi_R(F_initial)<=F_initial` imply

    E integral_0^tau integral D_R(F_recv,F_source) k nu dt<=Q.
                                                               (R8)

If `F_source<=R/4` and `F_recv>=R`, then R5 gives

    D_R(F_recv,F_source)=F_recv-phi_R(F_recv)>=R/2.      (R9)

Consequently the original receiving entrance from the low-height source
region costs at least R/2 per actual jump. This includes the one jump
which exits the original source box; no post-exit field is replaced by a
cemetery value.

## R3. Weak L1 and every strictly smaller receiving moment

Split the original receiving event `{F_recv>=R}` according to whether
the original source height is at most R/4. Equations R8--R9 pay its first
part. For the second part, the finite channel rate and R3 give

    N_A(F_recv>=R)
       <=2Q/R+beta_A E integral_0^tau 1_(F_source>R/4)dt
       <=[2+4 beta_A T]Q/R.                            (R10)

Also `N_A(whole)<=beta_A T`. Thus with

    C_A=(2+4 beta_A T)Q,
    M_A=beta_A T,

the exact uniform tail certificate is

    N_A(F_recv>=R)<=min(M_A,C_A/R).                     (R11)

For every fixed `0<p<1`, layer cake yields

    integral F_recv^p dN_A
       <= C_A^p M_A^(1-p)/(1-p).                       (R12)

When Q or M_A is zero the corresponding conclusion follows directly
and by the evident zero convention. No first receiving moment is
claimed: the weak-L1 bound alone allows a logarithmically divergent
first moment. This is why RHT does not replace ASL/JMR's true
height-stop overshoot estimate where a FIRST receiving moment is
actually needed.

The dependence on the mark channel is explicit. In particular
`beta_A` grows like `eta^(-sigma)` for `A_mark={|w|>=eta}`. R10--R12
are not a finite estimate for the unweighted infinite small-mark
receiver measure. The full small-mark transformed birth in R8 remains
valid and distinct.

## R4. A complementary relative-height identity

For reference, the smooth concave transform `log(1+F)` gives the exact
source

    (D+L_k)log(1+F)
       <=A/(1+F)-B/(1+F)
          -integral [r-1-log r] k nu,
    r=(1+F_recv)/(1+F_source).                         (R13)

Since `r-1-log r>=r/2-log 2`, this proves on each finite mark channel

    E integral_0^tau integral_(A_mark)
          (1+F_recv)/(1+F_source) k nu dt
       <=2[ E log(1+F_initial)+AT+log(2) beta_A T].     (R14)

The source denominator is the ACTUAL original height. It cannot be
replaced by a posterior average, a fresh selected contact height, or
an auxiliary-law height. R14 is useful for a normalized receiving
test, but R10 is the sharper unweighted receiving-tail consequence.

## R5. Passing a genuine lower height trace to receiving carriers

Here is a separately scoped compactness corollary. Let F_n, Z_n, tau_n
satisfy R1--R3 with common Q,T,lambda,Lambda. On a fixed compact time
and phase range suppose the live original occupation measures

    mu_n(dt,dz)=E[1_(t<tau_n)delta_(Z_n(t))]dt

converge weakly to mu. Fix a compact mark annulus A whose boundary has
zero stable mass. After passing to a subsequence, the finite actual
marked occupations N_(A,n) converge weakly to a measure N_A, and

    lambda mu tensor nu|_A <= N_A <= Lambda mu tensor nu|_A.
                                                               (R15)

The domination follows by testing nonnegative continuous functions
before passage; it does not identify a limiting Borel coefficient.

Assume a nonnegative extended lower-semicontinuous field H satisfies
the GENUINE joint lower trace

    H(t,z)<=liminf_n F_n(t_n,z_n)
           whenever (t_n,z_n)->(t,z) in the receiving compact. (R16)

For each fixed p in `(0,1)`, lower-semicontinuous sampling and R12 then
give

    integral H(t,z+(0,w))^p dN_A(t,z,w)<infinity.        (R17)

One may use finite truncations of H^p and continuous minorants to prove
this passage. The sequential lower trace R16 makes each such minorant,
up to an arbitrary fixed tolerance, eventually a lower bound for F_n^p
on the compact. Weak convergence and monotone convergence complete the
argument. Strong Lebesgue convergence alone would not justify R17.

By the LOWER domination in R15, the same finite-height conclusion holds
for `mu(dt,dz)nu(dw)` on A. An exhaustion of annuli and receiving velocity
compacts gives

    H(t,x,u)<infinity for
          mu(dt,dx,dv) tensor du-almost every (t,x,v,u). (R18)

The diagonal `u=v` has zero du measure and causes no problem. Projecting
out v shows that H is finite at Lebesgue-almost every receiving velocity
for the same ORIGINAL spatial occupation `mu^x(dt,dx)`. No density of
mu, or of mu^x, has been asserted.

EHT35's compatible extended-envelope lower trace is one possible source
of R16, when its field is bounded above by the SAME original F_n. If two
such extended height fields have disjoint finite-height sets, and each
has R18 on its own original cohort, their time-position occupations are
mutually singular. Indeed on a common spatial component both fields
would be finite at almost every velocity, contradicting disjointness.
This is a same-carrier assertion, not a proof that the two spatial
occupations have a positive common component.

## R6. Exact remaining obligations

RHT gives tight genuine receiving heights on a prescribed original law,
and transfers a real lower height trace to finite receiver channels.
It does not price a receiver selected at a random crossing time, infer
spacetime spatial absolute continuity, or give a common overlap lower
bound. Integrated receiver moments can stay finite while a receiving
height diverges at one crossing time. No target Hölder conclusion is
claimed.
