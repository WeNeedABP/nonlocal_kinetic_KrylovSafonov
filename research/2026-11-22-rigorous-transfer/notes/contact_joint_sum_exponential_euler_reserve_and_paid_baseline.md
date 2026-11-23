# Joint-sum exponential Euler reserve and its paid moving baseline

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **JSC35**. Status: exact finite/current algebra and actual-law
baseline estimates; independent audit requested. No full rough-current
or covariance-copy closure is claimed.

## 1. Actual exponential caps and the joint sum

Use the DCC/PGC pair on its one conservative law mu_t of mass M:

    0<=f_i<=H,  max(f_0,f_1)=H,
    A f_i+delta J_i<=C,
    D=f_0+f_1-H=min(f_0,f_1),  AD<=C.

Keep every true receiver. Fix beta>0, put g_i=exp(-beta f_i),
ell=exp(-beta H), and use one common Gaussian observation K:

    a_i=K(g_i mu),  P=a_0+a_1,
    pi=a_0/P,  f(pi)=pi^p+(1-pi)^p,
    N=int P f(pi),                         0<p<1/2.            (J1)

The letter f without an index denotes the scalar entropy shape only.
The joint base P is the sum of the two actual weighted priors; it is
not the original unweighted base K mu. The source first variations
are the TOTAL homogeneous Euler tests

    T_0=f+(1-pi)f',  T_1=f-pi f',
    phi_i=K^*T_i.                                             (J2)

Both are positive. They can also be written as the positive sum of
the base and colored Euler terms of the two geometric summands.
The exact exponential source completion from JBE35 applies to these
TOTAL tests. Its scalar debit is at most beta C N, because
sum_i int g_i phi_i dmu=N. The nonnegative exponential births and
paired-height reserves remain available.

Complete antecedents read: JBE35,
`contact_joint_binary_exponential_logarithmic_current.md`,
`30d2799680f03152ed2e4ea2b9322a5badb4cf4b`; PGC35,
`contact_pooled_cap_gray_height_and_all_exponential_sources.md`,
`d51f6af0382a6a33828fdc439d07c9addbe04fd8`; MPB35,
`challenge_paid_moving_power_baseline_and_jensen_fine_face.md`,
`4e437d99318afbef62b53d73116b5ac553331a01`; and the complete
inherited logconvex-height note `05849fb276f73f7753f3a000b67ddba486132df4`.
The present calculation concerns a different joint-sum Euler shape.

## 2. A uniform positive local fraction for the unsubtracted sum

Put r=pi, s=1-r, A_0=r^p, A_1=s^p and

    Delta_f=1+rs f f''/(T_0T_1).                              (J3)

For a local constant diffusion the ordinary entropy Fisher density
is -P f''|grad pi|^2. The exact exponential-completed output
quadratic density is

                       -P f'' Delta_f |grad pi|^2.            (J4)

Indeed sum_i pi_i T_i'=0, so the coefficient of Delta pi in
sum_i a_i T_i Delta log T_i vanishes. Differentiating that identity
and using T_0'=s f'', T_1'=-r f'' gives J3--4 pointwise.

Direct algebra gives the positive numerator

    B:=T_0T_1+rs f f''
          =(1-p)f^2+p^2 A_0 A_1/(rs),                         (J5)

and

    T_0T_1=B+p(1-p)W,
    W=A_0^2 s/r+A_1^2 r/s+A_0A_1(s/r+r/s).

Weighted AM-GM yields

    r^p s^(2-p)+r^(2-p)s^p<=r^2+s^2,
    W<=2 A_0A_1/(rs)<=2B/p^2.

Consequently

                     Delta_f>=p/(2-p)>p/2                    (J6)

for EVERY posterior r in (0,1). This is uniform in rare posteriors
and does not use an observed row replacement. It is a local
quadratic calculation; a full nonlocal Fisher comparison still
requires its actual finite-mark argument.

## 3. A full finite-mark sign for the constant-floor part

Define the Euler probability

    omega_0(r)=rT_0(r)/f(r),  omega_1=1-omega_0.

The same numerator J5 gives

                      omega_0'(r)=B(r)/f(r)^2>0.              (J7)

For two arbitrary posterior values r,r' in (0,1), put

    d_f(r,r')=sum_i omega_i(r)log[T_i(r')/T_i(r)].             (J8)

Differentiation in r' gives exactly

    partial_(r') d_f(r,r')
       = f''(r')f(r')/[T_0(r')T_1(r')]
                                      [omega_0(r)-omega_0(r')]. (J9)

Because f''<0 and omega_0 is increasing, r'=r is a global minimum
of d_f(r,.), with value zero. Hence d_f>=0 for EVERY oriented
mark, not only in the local Taylor limit.

To apply this to the native completion, keep JBE's literal observed
sender arrays n_i(y,w)=K(q(z,w)g_i(z)mu(dz)). Gaussian logarithmic
Jensen bounds the original completed current from below by

                  (1/2)int sum_i n_i T_i delta_(Lw)^2 log T_i.

If a strict constant floor c is split from q, its array is exactly
c a_i. Its oriented output contribution is then
c P f d_f(r,r'), which is nonnegative by J8--9. This is an exact
full-mark sign. The remaining arrays K((q-c)g_i mu) are still the
actual sender arrays and need not be equal across colors. No sign
or uniform Fisher reserve for that rough part is inferred here.

## 4. A true paid baseline gives an exact zero Jensen face

Define the homogeneous concave function

    H_p(a,b)=(a+b)^(1-p)(a^p+b^p)

and the ACTUAL unobserved baseline

    U_p(t)=int H_p(g_0,g_1)dmu_t,
    Z_p=N-U_p.                                                (J10)

Concavity and homogeneity, applied to the original Gaussian source
posterior under K mu, give Z_p>=0. The baseline is the literal
zero-observation face, so Z_p has exactly zero fine face. Native
two-anchor zero births with vectors (1,ell) and (ell,1) give a
strictly positive coarse Jensen gap at every fixed nondegenerate
Gaussian observation.

Because max(f_0,f_1)=H, the unobserved expression is the scalar

    F_p(D)=H_p(exp(-beta D),ell).

It is decreasing and convex in D. In fact

    log F_p(D)=(1-p)log(exp(-beta D)+ell)
                         +log(exp(-p beta D)+ell^p)

is convex, and

                    -beta F_p<=F_p'<=0,  F_p''>=0.             (J11)

The complete nonlocal convex chain and AD<=C therefore imply

    A F_p(D)>=C F_p'(D)>=-beta C F_p(0).                       (J12)

Let B_p=F_p(0) and suppose U_p(0)>=B_p M-epsilon_0, as at the
native zero-gray entrance. Since U_p<=B_p M, the two signs of its
true calendar variation satisfy

    int(dU_p)_-<=beta C B_p MT,
    int(dU_p)_+<=epsilon_0+beta C B_p MT.                       (J13)

Thus the adverse source from subtracting the ACTUAL moving
baseline is paid. With beta=b/H, fixed b>0, this is O(1/H), and
ell=exp(-b) stays strictly between zero and one. On these actual
capped priors one additionally has

    ell/(1+ell)<=pi<=1/(1+ell),
    T_i=2+O_b(p) uniformly as p tends to zero.                 (J14)

The lower posterior bound follows sourcewise from
ell g_1<=g_0<=ell^(-1)g_1 and survives the SAME Gaussian average.
J14 explains why a total exponential Euler completion can be much
smaller than a singular independent-base colored completion. It
does not change a clock relative to N into a clock relative to Z_p.

The constant in J14 is two because the entropy is the unnormalized
SUM of two terms. Its gradients are O_b(p), as used in the local
interpretation. The predecessor `40f21d9313659b532e4f5edd8a21926c3fbe4ad5`
is preserved at `../versions/contact_joint_sum_euler_40f21d93.md`;
the root identified this normalization correction before the audit.

The parameter p is FIXED in J13. If it varies, U_p has a genuine
additional parameter derivative which must be retained. Neither its
sign nor a cancellation with N's derivative is silently assumed.

## 5. Subtracting the joint mass before completion is different

The alternative scalar shape h(r)=f(r)-1 has total Euler tests
S_i=T_i-1. Although S_i>=0, their completed local fraction is

    Delta_h=1+rs h h''/(S_0S_1).

It does NOT inherit J6. For every fixed p in (0,1/2), as r tends
to zero, exact expansion gives

    S_0S_1+rs h h''
       =-p(1-p)^2 r^p+(1-p)r^(2p)+o(r^p),
    S_0S_1~p(1-p)r^(2p-1),
    Delta_h~-(1-p)r^(1-p)<0.                                 (J15)

In the first line the displayed r^(2p) term records the first
positive correction; only the negative leading r^p coefficient is
needed for the stated asymptotic. Thus the mass-subtracted TOTAL
Euler completion eventually has a negative rare-posterior local
fraction. A calculation at a moderately small r can miss the sign.

J10 instead keeps the unsubtracted positive total Euler current and
subtracts the true calendar baseline AFTER deriving that identity.
Its debit is J13. The still-open step is a complete SAME-law rough
current and covariance-copy estimate for Z_p, with the actual
baseline and parameter derivatives retained. J6, J9 and J13 are
positive exact interfaces, not a resolution of the target.
