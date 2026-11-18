# Fixed power, a slowly varying log-fast profile, and vanishing native L1 prices

Date: 2026-11-18 UTC. Author: /root/forecast_energy.
Identifier: **FQS30**, version 1.
Status: proposed complete observation and parameter lemma; independent audit requested.
The compatible auxiliary dilation is retained as an UNPROVED signed-current
obligation. A small inverse-kernel mark clock is not claimed to pay it.

Fixed run: 2026-11-18 14:15:50--22:15:50 UTC.
Preserved directly through GitHub while the execution filesystem is unavailable.

## 1. Why a fixed power is useful

FLG30 used q->infinity, D=q^a and one fixed log-fast exponent b>1.
A deterministic profile depending on the sharpness parameter permits
q to remain a sufficiently large FIXED structural integer. This removes
growing factors such as C0^q from native L1 work and true-stop estimates.

The actual row, original bit and true stopping laws remain CPB/RHI.
Only the independent observation is changed. It is never fitted to an
output, path, receiver or current optimizing decision.

Let n=2d. Fix a Student power m_s>n/2 and a constant c_g>m_s.
If a later calculation needs specific finite polynomial noise moments,
choose m_s and c_g large enough for those FIXED orders. No assertion
of all moments uniformly as the profile varies is needed.

For 1<=b<=3/2 define

    g_b(z)=C_b exp[-c_g(log(e+|z|²))^b],
    j(z)=C_s(1+|z|²)^(-m_s).                         (FQS1)

The normalization constants C_b are bounded above and below uniformly
on this interval. Indeed the unnormalized density is at most
(e+|z|²)^(-c_g), and its integral over a fixed unit ball is bounded
below. Also g_b<=C j uniformly, since c_g>m_s.

The first and second logarithmic derivatives of g_b and of the scaled
mixture below are uniformly bounded for b in [1,3/2]. The uniform-center
shift bound from FLG gives

    positive log ratio <=C_log[1+log(1+|h|)]^b,       (FQS2)

with C_log fixed independently of b and q. A polynomial alternative
for the scaled mixture is

    positive log ratio
        <=log(1/epsilon_mix)+C+2m_s log(1+|h|).       (FQS3)

All constants in this note may depend on the fixed c_g,m_s.

## 2. Explicit choices keeping both neighboring powers legal

Choose a fixed integer q sufficiently large that q-2>4m_s/sigma and

    kappa_q=sigma(q-2)/(16 C_log)>1.                  (FQS4)

Enlarge C_log harmlessly so the constant absorbs the factor
(1+y)^b<=2^(3/2)y^b for y>=1. Define the FIXED number

    c_qprofile=(1/2)log kappa_q>0.

Let A=A(alpha) tend to infinity with A=o(log(1/alpha)); for example
A=log log(1/alpha). Define the deterministic profile exponent

    b_A=1+c_qprofile/log A.                          (FQS5)

For all sufficiently small alpha this lies in [1,3/2].
The power q itself does not vary.

Set

    delta=delta0 alpha A,
    eta=C_M alpha A,
    r_f=exp(-sigma K A),       K>delta0+1,
    epsilon_mix=exp(-B_mix A),
    epsilon_pad=exp(-B_pad A).                       (FQS6)

The constants delta0,K,M,B_mix,B_pad are fixed before alpha tends
to zero. All classical and true-box limits are still taken first
at fixed alpha and fixed parameters.

The native small ratio is

    q alpha/delta=q/(delta0 A)->0.                  (FQS7)

Thus all finite-power raw moment estimates in FKG/WFC apply eventually.
Their constants may depend on the fixed q but not on alpha.

## 3. Compatible observation and an optional fixed noise amplitude

Let

    D_r=(rI,I)^T,
    Gamma_r=int_0^r s^(2/sigma-1)D_sD_s^T ds.

For one fixed a_noise>0 use

    Sigma_r=a_noise^(2/sigma)Gamma_r,
    z=Sigma_r^(-1/2)Y,

    G_r(Y)=det(Sigma_r)^(-1/2)
               [g_(b_A)(z)+epsilon_mix j(z)]/(1+epsilon_mix).
                                                               (FQS8)

This note uses the SCALED Student component when discussing the
a_noise dependence. The center is the actual future-free chart
Xi_t=(X_t+(T-t)V_t,V_t).

The normalized physical mark has scale
h=(a_noise r)^(-1/sigma)w, up to the same fixed Gramian matrix as FLG.
Hence its stable radial measure contributes exactly
(a_noise r)^(-1). The shift constants in FQS2--3 do not depend on
a_noise for this scaled mixture.

The compatible age derivative remains the genuine mixture derivative.
Its Student contribution is bounded by a structural multiple of 1/r,
and its fast score is

    c_g b_A [log(e+|z|²)]^(b_A-1)
                  |B_r^T z|²/(e+|z|²),

with the same compatible projection factor as FLG. The amplitude
a_noise does not make this logarithmic dilation disappear.

## 4. Uniform all-mark bound, including the full heavy tail

For each of the two hinge exponents m=q and m=q-1, put theta=1/(m-1).
The original even-row inverse-kernel estimate is

    (m-1)L_crow(G_r^(-theta))/G_r^(-theta)
              <=C_* c_+/(a_noise r),   r_f<=r<=1.    (FQS9)

Here C_* is independent of q,A,B_mix,K,M once q satisfies the fixed
lower bounds and alpha is sufficiently small. It depends on the
fixed kernel constants c_g,m_s,d,sigma. The threshold may depend
on q and every fixed schedule parameter.

Proof: the paired |h|<=1 estimate uses the uniform logarithmic
derivatives and is bounded by C|h|² as in FLG. For |h|>=1 write
y=log|h|. The radial stable measure is a fixed multiple of
exp(-sigma y)dy.

On 1<=y<=A², FQS5 gives

    y^(b_A-1)<=exp(2 c_qprofile)=kappa_q.

Using the smallest denominator q-2, FQS2 and FQS4 imply
theta l_+<=sigma y/4 after the harmless enlargement of C_log.
The bounded interval 0<=y<=1 is paid directly. Thus

    (m-1)(exp(theta l_+)-1)
       <=C(1+y)^(3/2)exp(sigma y/4),

whose stable integral is uniformly finite.

For y>=A², use the polynomial alternative FQS3. Since
2m_s/(q-2)<sigma/2, its positive stable tail is at most

    C q exp[C B_mix A/(q-2)-c_sigma A²] ->0.          (FQS10)

This proves FQS9 for every original even row, every center and both
neighboring powers. It is not a truncated or posterior-conditioned
estimate.

For a fixed-heavy Student component one gets the additional
Q log(1/r)<=sigma K Q A in the alternative log ratio, still dominated
by A². Thus a fixed-heavy variant also has a finite uniform mark
bound for each fixed a_noise. Its constant may depend on a_noise,
so the simple explicit 1/a_noise conclusion below is asserted only
for the scaled mixture FQS8.

## 5. The fine fast-noise exponent remains adjustable with fixed q

For R=exp(k A), k>0 fixed, a radial change y=log|z| gives

    P_(g_(b_A))(|N|>R)
       <=C exp[n k A-c_g(2kA)^(b_A)].                (FQS11)

The derivative of c_g(2y)^(b_A)-ny is eventually bounded below by a
positive constant because 2c_g>n, so the tail integral has the same
exponential upper bound up to a fixed factor. Uniform bounded
normalizations were checked in section 1.

By FQS5,

    (2kA)^(b_A-1)->exp(c_qprofile)=sqrt(kappa_q).

Consequently the asymptotic fast-noise rate per A is

    B_fast(k,q)=k[2c_g sqrt(kappa_q)-n].              (FQS12)

It tends to infinity as the FIXED structural integer q is enlarged.
This is the crucial fine-face gain. At a fixed q the rate is finite,
so one must choose q large enough BEFORE demanding a particular
fine exponent. The phrase 'any fine exponent at this fixed q'
would be false and is not used.

For the fine input decision in FQS6 take k=K-delta0-1>0.
The fixed noise amplitude changes the physical distance only by
a fixed factor. The good-input kinetic distance is at most

    C_(a_noise)exp[-(delta0+1)A],

whose alpha-th power is below 1-delta for small alpha. The exact
sharp-modulus interval containment therefore gives zero powered
loss on all good inputs, just as in FGH.

On the actual phase set R_kin<=exp(M A), the range envelope is
O<=C_M alpha A and eta supplies the same expanded interval range.
The bad-phase contribution is at most C_(q,M)exp(-M beta A/2).
The whole heavy component is paid by epsilon_mix times a bounded
fixed-q raw moment. The same is true for a fixed-heavy variant.

Thus for a desired fixed fine exponent B_*>0, choose q so that
B_fast(K-delta0-1,q) exceeds B_*/p with a strict margin, then choose
M,B_mix,B_pad large enough. This gives for a fixed 0<p<=1

    E_p(fine)<=C exp(-B_* A).                       (FQS13)

The ordering is legal: C_* in FQS9 is independent of q after its
threshold, while B_fast grows with q. The other choices affect
only fixed constants in the raw moments and the harmless threshold
in FQS10. Output padding is included in FQS13.

At the coarse face g_(b_A) converges locally uniformly to the
positive normalized density proportional to (e+|z|²)^(-c_g).
The original good initial submasses give

    c0[1-C alpha/delta]^q->c0>0.

There is therefore no loss of the coarse anchor.

## 6. All native source and true receivers still pass

At fixed q,

    E[1+eta/delta+O_*/delta]^(kq)<=C_(q,k,M)

for every fixed k used in the proof. The normalization 2^(q-1)
is a fixed structural constant.

The ordinary native source, after the fixed-alpha classical limit,
is at most C_q alpha²/delta. Under padding and a maximum fine-clock
weight it has size at most

    alpha exp(C A),

up to fixed powers of A; it vanishes because A=o(log(1/alpha)).
Actual opposite endpoint receivers have at most the existing
C_q sqrt(alpha) price, which also survives these weights.
Middle receivers remain exactly zero. True box powers vanish
first because q alpha<beta eventually.

All statements retain the full raw receiver and use finite moments.
The profile exponent is fixed during each classical limit; its
dependence on alpha causes no change in that order.

## 7. A genuinely vanishing native L1 derivative price

Fix q and R_eta as above. For every allowed decision, color and
alive original state,

    |ell_(i,a)'(H)|
       <=C_q delta^(-1)Theta_N(O),
    N=2(q-1),    Theta_N=(1+2O/delta)^N.              (FQS14)

WFC30 on the SAME stop gives

    E int Theta_N(O)
         [|TW|+|L_crow W|+A_W]dt<=C alpha            (FQS15)

after the fixed-alpha classical limit. For any common normalized
kernel, any actual minimizing decision a_y, and outer power one,

    int dy E[|ell'(H)|G_r |TW|]
          <=C_q delta^(-1)E[Theta_N(O)|TW|],

and analogously for |L_crow W| and A_W. No copied-receiver
transport derivative is inserted.

Consequently, for every fixed 0<=gamma<1,

    int_(T1)^(T2)int_0^(T-r_f) r^(-gamma)
          int dy E[|ell'(H)|G_r |TW|]dt dT
                      <=C_(q,gamma)alpha/delta
                      <=C_(q,gamma)/A ->0.          (FQS16)

Fubini integrates the age factor against the SAME original native
measure, using int_0^T2 r^(-gamma)dr<infinity. The conclusion applies
even if that measure has no bounded density. It applies equally to
the other two quantities in FQS15.

GBC30 supplies the stronger decision-uniform jump-curvature budget

    B_native([0,T])<=C_q alpha/delta=C_q/A,

and its p=1 Gaussian mixed-current comparison has no additional
age factor. These are independent actual-law consequences of using
fixed q, not deductions from a false uniform Gaussian mark bound.

## 8. What can and cannot be made integrable by enlarging the noise

In the scaled observation FQS8, the inverse-kernel mark clock is

    gamma_mark=p C_*c_+/a_noise.

At p=1, a sufficiently large FIXED a_noise makes gamma_mark<1.
All coarse and fine arguments remain legal; the amplitude is a
fixed structural factor. This allows horizon averaging of genuine
native finite measures or added true stopping measures in the
FNH/SAC/PCM ledger with that inverse-kernel weight.

It does NOT pay the auxiliary dilation. In particular:

- The compatible fast and Student dilation terms remain in the
  exact signed native ledger.
- A full frozen Gaussian comparison has its own exponent involving
  its dilation; that exponent is not automatically small when
  a_noise is enlarged.
- For outer p<1, the actual multiplier beta_y prevents one from
  reusing the unweighted normalization argument in FQS16.
- Added true stops still need their complete receiving secants.
  They may be paid at p=1 with an integrable horizon weight, but
  they cannot simply be omitted.

Thus the new fixed-power schedule supplies legal fine faces and
vanishing native L1 prices. The unrestricted Holder proof still
needs the actual signed reserve-versus-dilation estimate.

## 9. Source and novelty record

This note derives a variable observation profile from the exact
bounds already written in:

- FLG30 v2: 9a49d2ac18389fc7bc1c1ce48535ac1b0d012f5a.
- FLG independent audit: 60395f07f8af67014675f7c65f2900f02d5b7f52.
- FKG30 v1: c8b280815e3e4b819260dc09a2addd6345481ed4.
- WFC30 v1: 609928baa2f39b5307d6e4d15a1f5f7ae8c82a90.
- GBC30 v1: 75938f0c5391498ee283f78d9a18ec1b32963c8e.
- FGH30 v1: e61dc208dbad20ff12859e70775cae676b2cba4b.
- CPB v2: 9c264371414cff9e6206dfe9c9abb6c36147c00d.

The new assertions are the explicit fixed-q profile FQS4--5,
the A² full-mark split FQS9--10, the adjustable fine rate
FQS12, and the resulting fixed-q native L1 payment FQS16.
The signed dilation gate remains explicit.
