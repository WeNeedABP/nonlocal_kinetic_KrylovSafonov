# Selected folded rows can oscillate rapidly under a small original source

Date: 2026-11-13. Author: /root/native_communication.
Abbreviation: SOV.
Status: proved auxiliary temporal-prediction diagnostic; independent audit requested.
No target counterexample or native current bound is claimed.

## 1. Why this test is new, and its limitation

GSM selects its baseline from the original classical field rather than
retaining an arbitrary original coefficient. CRS therefore suggests
testing whether that special selection supplies a useful temporal
modulus or a last-snapshot row prediction estimate.

The answer to the generic absolute version is negative. The example
below has a two-sided original PDE source of size O(alpha), globally
one-bit field error O(alpha^2), and full centered curvature O(alpha^2).
Its exact folded selector has order-one temporal oscillations at
frequency alpha^(-1). Every all-mark GSM approximation within lambda/8
retains those oscillations. On an actual full baseline path, a fixed-rate
last-row snapshot has a nonvanishing mean-square prediction error on a
fixed positive time interval.

This does not estimate the signed posterior current. In particular,
multiplying the oscillation by a small field risk may make it harmless.
The example has only one native bit; it lacks the two-anchor oscillation
required by the original contradiction. It is not a refutation of the
authoritative Holder estimate.

KPG already proves that small original-field work does not imply
spatial coefficient synchronization, even for an exact homogeneous
original PDE. The specific new point here is a positive-time,
actual-path temporal prediction test for the GSM-selected and uniformly
smoothed row, directly applicable to the generic modulus step in CRS.
No assertion that KPG's earlier obstruction is new is intended.

Exact sources used:

- GSM v2: 56bc611c05c4d75045a0b37a1f0ff2e354fced1a.
- CRS: f9cfd1d036cc5fc7706938fc56d980b2ee6b01f0.
- KPG v2: ddf49e612a04347725bb6840f98a1f8d1d51e68b.
- CPB folded selector, as explicitly restated in GSM1.
- GSR natural-transform bounds:
  3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4,
  only for the optional natural-row extension in Section 7.

## 2. A globally bounded smooth original field

Fix d=1, 0<sigma<2, and 0<lambda<=Lambda. Write

    nu(dw)=|w|^(-1-sigma)dw,
    r0(w)=min(w^2,1),
    psi(a)=a/sqrt(1+a^2).

Choose fixed nonnegative smooth compactly supported functions chi and phi:

    chi(x)=1 for |x|<=1/4,   supp chi subset (-1/2,1/2),
    phi(v)=1+cos v for |v|<=1,   supp phi subset (-2,2),
    0<=chi<=1,   0<=phi<=C.

A smooth positive cutoff multiplying 1+cos v gives such a phi.
For integers n tending to infinity, put

    alpha_n=1/n,
    epsilon_n(t)=alpha_n^2/(1+t)^2,
    a_n(t)=5(1+sin(nt)),
    W_n(t,x,v)=epsilon_n(t)a_n(t)chi(x)phi(v).        (SOV1)

These functions are defined on the entire fixed strip [0,H+1].
For all sufficiently large n, 0<=W_n<=C alpha_n^2<1/4 globally.
Consequently H_(W_n)=min(W_n,1-W_n)=W_n everywhere: there is no
gray band or fold cusp anywhere in this example.

Take the original admissible kernel to be the constant lambda stable
row, and define

    h_n=(partial_t+v partial_x)W_n-L_lambda W_n.      (SOV2)

Then W_n is a bounded classical solution of the original target
equation with that exact full kernel. Direct derivative bounds give

    ||W_n||_infinity<=C alpha_n^2,
    ||h_n||_infinity<=C alpha_n.                     (SOV3)

Indeed differentiating a_n costs n, so its time term is
O(alpha_n^2 n)=O(alpha_n). The derivative of epsilon_n and the
transport cutoff cost O(alpha_n^2); the velocity support makes
v chi'(x)phi(v) bounded. For the full velocity operator, bounded
second derivatives control small marks and boundedness controls
all large marks.

The complementary field 1-W_n solves the same original equation
with source -h_n. Thus the original source estimate is genuinely
two-sided, rather than only an upper-source inequality. This
observation does not create two near-bit source populations for
one common W_n.

Pointwise, for every uniformly upper-bounded even row q,

    A_(W_n):=integral |delta_w^2 W_n|nu(dw)
                                          <=C alpha_n^2,
    integral |Delta_w W_n|^2 q nu(dw)       <=C alpha_n^4,
    |(partial_t+v partial_x+L_q)W_n|        <=C alpha_n.
                                                        (SOV4)

The centered bound follows from
|delta_w^2 W_n|<=C alpha_n^2 r0(w); the square bound follows from
|Delta_w W_n|<=C alpha_n^2 min(|w|,1).
All tails are included. For the immutable bit I=0, every phase
and receiver error is pointwise at most C alpha_n^2, under every
actual law. These are direct bounds, not a transfer of occupation.

## 3. The exact selected row retains full oscillation

Let

    m=(Lambda+lambda)/2,  b=Lambda/2,

and use precisely GSM's folded selector:

    q_n(t,x,v,w)
      =m-b psi(delta_w^2 W_n/[epsilon_n(t)r0(w)]).    (SOV5)

Since H_W=W and the gray cutoff is identically one, no extra
GSM preselection factor appears. On |x|<=1/4 and
|v|+|w|<1, with |w|<1,

    delta_w^2 W_n/[epsilon_n(t)r0(w)]
      =a_n(t) A(v,w),
    A(v,w)=2 cos(v)(cos(w)-1)/w^2.                    (SOV6)

Choose a fixed small r>0 so that, on

    |v|<=r/2,    A_r={w:r/2<=|w|<=r},

one has -1<=A(v,w)<=-9/10. The annulus A_r has finite positive
nu mass. Thus

    q_n=m+b psi(a_n(t)|A(v,w)|)

there. Define two sets of times

    Low_n={t:a_n(t)<=1/10},
    High_n={t:a_n(t)>=9}.                            (SOV7)

On Low_n, psi(a_n|A|)<=1/10. On High_n,
psi(a_n|A|)>=psi(81/10)>99/100. Hence for any two phase states
in this same compact sender set, and every w in A_r,

    q_n(t_high,z_high,w)-q_n(t_low,z_low,w)
                                  >=(89/100)b.       (SOV8)

Let q_(s,n) be any GSM all-mark smooth approximation satisfying
its structural interval and

    |q_(s,n)-q_n|<=lambda/8                          (SOV9)

on the good senders. Here every sender is good, so this approximation
holds globally. It follows from SOV8 that

    q_(s,n)(t_high,z_high,w)
         -q_(s,n)(t_low,z_low,w)
       >=(89/200)Lambda-lambda/4
       >=(39/200)lambda
       >=lambda/8=:c_gap.                           (SOV10)

The conclusion applies to every allowed choice of the individual
GSM smoothing scales. Uniform approximation cannot average these
oscillations away while retaining SOV9.

## 4. A compact event of structural positive probability

Run the actual full q_(s,n) kinetic baseline from X_0=0 and an
independent velocity with any one fixed product receiver density
which is positive near zero, for example the normalized natural
Student r_0(v)=c<v>^(-1-sigma). Keep I=0.

The actual laws exist by GSM's construction. Their rows all lie
in [lambda/2,Lambda+lambda/2], are even, and retain every mark.
The standard even-row maximal estimate gives, uniformly in n
and in the initial state,

    P(sup_(t<=H)|V_t-V_0|>r/4)<=C H r^(-sigma).       (SOV11)

A direct proof splits at mark size comparable to r. The probability
of any larger proposal is O(H r^(-sigma)); the remaining compensated
martingale has quadratic variation at most C H r^(2-sigma), and
Doob's inequality gives the same bound. Evenness removes the
truncation drift. No derivative of q_(s,n) is used.

Choose one fixed structural H>0 small enough that the right side
is at most 1/2 and H r/2<=1/4. Then the event

    E_n={ |V_0|<=r/4,
          sup_(t<=H)|V_t-V_0|<=r/4 }                (SOV12)

has probability at least

    p_0=(1/2)P(|V_0|<=r/4)>0,

independent of n and of the individual smoothing scales. On E_n,
|V_t|<=r/2 and |X_t|<=1/4 for all t<=H. Both the incoming
and postjump states remain in the compact sender set required
by SOV10. The field and its exact original PDE remain defined
through H+1, giving a fixed future buffer beyond this interval.

## 5. Actual temporal variation is unbounded

On E_n, take the deterministic successive peak and trough times
of a_n in [0,H]. At each adjacent pair the L2(A_r,nu) distance
between the two actual rows is at least

    c_gap nu(A_r)^(1/2).

There are at least c nH-C such pairs. Therefore, if TV denotes
the path total variation with values in L2(A_r,nu),

    E TV_[0,H](q_(s,n)(t,X_t,V_t,.)|_(A_r))
                              >=c nH-C.             (SOV13)

The bound follows from finite deterministic partitions; it does
not assume that the full variation is finite. Smooth coefficients
and cadlag phase paths give a cadlag row path on this finite
annulus, so the usual measurable variation is well defined.

In particular the original small source and full field-work bounds
SOV3--4 do not furnish a uniform absolute temporal variation bound
for this selected row. Their smallness cannot by itself pay an
unweighted row derivative or its absolute variation.

## 6. Fixed-rate last-row prediction fails on the actual path

Independently of the entire physical path, run a Poisson snapshot
clock of a fixed rate kappa>0, beginning at age zero. Let S_t be
the most recent snapshot before t when at least one has occurred.
The stored row is the actual row at
(S_t,X_(S_t),V_(S_t-)), with the incoming convention; almost surely
a snapshot is not a physical jump.

Define the finite-annulus mean-square prediction error

    E_n^snap=
      E integral_(H/2)^H 1_{N_t^snap>=1}
          integral_(A_r)
             |q_(s,n)(t,X_t,V_t,w)
                 -q_(s,n)(S_t,X_(S_t),V_(S_t-),w)|^2
                                      nu(dw)dt.      (SOV14)

This is an actual-path quantity, not a frozen prior. The snapshot
schedule is independent of all physical noise, and does not
control or reweight the physical dynamics.

Whenever E_n holds, t belongs to Low_n and S_t belongs to High_n,
SOV10 bounds the inner squared row distance below by
c_gap^2 nu(A_r). The last-snapshot density is exactly

    P(S_t in ds)=kappa e^(-kappa(t-s))ds,   0<s<t.

Consequently

    E_n^snap >= p_0 c_gap^2 nu(A_r)
        integral_(H/2)^H 1_(Low_n)(t)
           integral_0^t kappa e^(-kappa(t-s))
                           1_(High_n)(s)ds dt.        (SOV15)

Let p_L,p_H>0 be the fractions of one period satisfying the two
conditions in SOV7. The inner convolution converges uniformly
for 0<=t<=H to

    p_H(1-e^(-kappa t)).

For an explicit proof, the primitive of
1_(High_n)-p_H has sup norm at most C/n. Integration by parts
against the exponential kernel bounds its convolution by
C kappa/n. Period averaging of the outer indicator then gives

    liminf_(n->infinity) E_n^snap
       >=p_0 c_gap^2 nu(A_r)p_L p_H
              integral_(H/2)^H(1-e^(-kappa t))dt
       >0.                                           (SOV16)

Thus no fixed snapshot rate can approximate these GSM-selected
rows in this generic mean-square sense, even though SOV3--4 tend
to zero. The observation window and future buffer are fixed.
The conclusion already occurs on a finite annulus; it is not an
infinite-mark integrability artifact.

The constants may depend on the chosen fixed kappa, which is
appropriate: the statement is failure for every fixed rate as
n tends to infinity, not one lower bound uniform as kappa tends
to infinity after n.

## 7. Optional extension to the actual natural residual row

The same temporal test can be placed directly on the natural
Doob row used by FRR/CRS. Let

    g(v)=c_g<v>^(-1-sigma),
    Q_n(t,x,v,w)=q_(s,n)(t,x,v,w)g(v+w)/g(v),
    rho_n=Q_n-(A0+a_*/2)ell(w).

Choose r smaller, if necessary, so that on |v|<=r/2, w in A_r,

    |g(v+w)/g(v)-1|<=delta_g,

where 2(Lambda+lambda/2)delta_g<c_gap/2.
The Student ratio tends uniformly to one on these shrinking
compact sets. SOV10 then implies a row gap at least c_gap/2
between each high and low time, for arbitrary sender states
in the compact event. The fixed residual subtraction cancels
between the two compared rows.

The natural law is the actual conservative GSR transform, not a
row obtained by declaring the multiplier even. Its small odd
part and canonical drift are bounded; its complete large-mark
rate is uniformly bounded, as proved in GSR and rechecked in the
FRR v2 audit. A small-time compact event of positive structural
probability follows by the same large-jump/small-martingale
argument, now also requiring H times the bounded drift to be
smaller than r/8. The fixed product receiver r_0 g/int r_0 g
is positive near zero, so it supplies a fixed initial compact
mass.

After this smaller structural H is fixed, SOV13--16 hold for
rho_n along this actual natural law with adjusted constants.
All physical receiving marks remain present. This extension
concerns row prediction only; it makes no claim that its
signed native Brier mismatch is adverse.

## 8. The legitimate monotonicity identity and its missing payment

For reference, the unsmoothed scalar selector does have an exact
useful structure. At the same physical time and mark, write

    d=delta_w^2 H(z),  d'=delta_w^2 H(z'),
    q=m-b psi(d/[epsilon r0]),
    q'=m-b psi(d'/[epsilon r0]).

Since psi is increasing and 1-Lipschitz,

    (q-q')(d-d')<=0,
    epsilon r0 |q-q'|^2
                 <=-b(q-q')(d-d').                  (SOV17)

The second inequality is cocoercivity of this particular scalar
map: divide by epsilon r0 and use
|psi(a)-psi(a')|^2<=(psi(a)-psi(a'))(a-a').

This identity is before the GSM phase/mark averaging. Averaging
may be handled with a corresponding integrated expression and
Jensen, but it does not identify that expression with native work
at one unshifted sender. The right side involves curvature
differences at two actual or translated states. Neither a generic
absolute temporal row payment nor the needed signed posterior
mismatch bound follows from SOV17 alone.

## 9. Exact unresolved mathematical action

The special selector structure remains a legitimate input for a
field-dependent or signed estimate. The diagnostic only rules
out replacing that task by an unweighted row modulus, an absolute
row variation estimate, or a fixed-rate row-distance approximation
deduced from the small original source and small field work.

The two-color, two-anchor native constraints are absent here and
must be used in any closing communication argument. No target
resolution is asserted.
