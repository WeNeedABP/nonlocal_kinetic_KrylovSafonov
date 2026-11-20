# The same native birth transfers unbounded intrinsic energy away from the terminal mirror region

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **BVE34**.
Status: exact original-source transfer with actual moving entropy
tests. The terminal region is retained separately; no passive matrix
sign or scalar-row profile transfer is asserted.

## 1. Inputs and the energy class

Use BVT34, exact **6f0cae330332ad429858616e5c58915dd793af89**,
and the exact PMG intrinsic energies of IGS34 v2 and EBI34/ICT34.
The full current IGS, EBI and ICT notes were read. EBI's fractional
revision is **e2b2fc1165d7b2b8e2425f3ecb103ae3d395a9f1**.

Fix the genuine original residual Q mark and normalized fraction s.
Let `K_s>=0` be an actual intrinsic energy satisfying, conditionally
on every incoming parent and Q,

    K_s<=C_0/(1-s),
    E int_0^1 K_s ds<=C_1.                         (BVE1)

These hypotheses hold with structural constants for the full EBI
energy Kbar and the nonnegative ICT energy K^kappa. To verify the
pointwise assertion rather than infer it from a mean bound, bounded
positive heat tilts give

    |b_s|<=C/(1-s)^(1/2),
    ||J_s-I||<=C,       ||grad J_s||<=C/(1-s)^(1/2).

EBI's entropic terminal corrector is explicit: its positive martingale
is a constant multiple of
`P_(1-s)(f^(1+4c rho))(B_s)/P_(1-s)f(B_s)`.
Its logarithmic martingale coefficient is consequently also bounded
by `C/(1-s)^(1/2)`. All terms in Kbar therefore obey BVE1's first
inequality. The bounded-potential endpoint identity gives the second;
the ICT modification has the same bound. This argument would NOT
apply merely from an arbitrary bounded terminal martingale without
the stated heat-ratio representation.

The future strictly future clock and its Schur quantity c0 are as in
BVT/PSC. Let `0<vartheta<1` and keep only the nonterminal region

    Q(1-s)>vartheta c0.                            (BVE2)

No claim is made that the discarded intrinsic energy is small. The
associated matrix/history terminal region has the separate CWT
payment; energy needed there must be retained on its correct side.

## 2. A weighted entropy energy is Lipschitz in the raw feature L2 norm

At one fixed fraction, let two pairs of actual features f_i,h_i lie
in `[k,1]` on the SAME common latent carrier mu. Their observed
populations use the same Gaussian K_obs and their own complete
Hellinger first variations. Define

    S_K(f)=sum_i int T_i^f(y)
                       K_obs[f_i K_s mu](y)dy.     (BVE3)

Using the pointwise test comparison BVT7 and conditional Jensen,

    |S_K(f)-S_K(h)|
       <=C k^(-3/2)
          sqrt(int sum_i|f_i-h_i|^2 dmu)
          sqrt(int K_s^2 dmu).                    (BVE4)

For the fixed-test feature difference, this is ordinary Cauchy--Schwarz
on the latent carrier and the bound `T_i<=1/(2sqrt k)`. For the test
difference, write `r=K_obs mu` and use

    int r E_raw[sum|f-h||y] E_raw[K_s|y]dy
       <=sqrt(int sum|f-h|^2 dmu)
                                    sqrt(C int K_s^2 dmu).

Thus no independence of the original source and the intrinsic energy
is assumed, and no posterior is resampled. Unlike BVT6, there is no
Gaussian score or leverage in BVE4.

## 3. Transfer from arithmetic heights to frozen physical pre-features

Use the actual floored arithmetic and pre-features from BVT9. Let
`D_Q` be the incoming-carrier average of the sum of both original
expected Bregman jumps for that mark. BVT4 gives at EVERY fraction

    int sum_i|f_i(s)-h_i|^2 dmu<=36D_Q.             (BVE5)

Write `s_*=1-vartheta c0/Q` when Q>vartheta c0; otherwise BVE2 is
empty. BVE1 gives `int K_s^2 dmu<=C_0(1-s)^(-1)int K_s dmu`.
Cauchy--Schwarz in s, retaining the exact upper endpoint s_*, yields

    int_0^(s_*) sqrt(int K_s^2 dmu)ds
       <=sqrt[C_0 log(Q/(vartheta c0))
                                     int_0^(s_*) E_mu K_s ds]
       <=C sqrt(log(Q/(vartheta c0))).             (BVE6)

Here the incoming carrier has mass at most one. Combining BVE4--6,

    int_(BVE2) |S_K(f)-S_K(h)|ds
       <=C k^(-3/2) sqrt(D_Q)
                     sqrt(log_+(Q/(vartheta c0))). (BVE7)

Now include the actual EBI/ICT full-mark weight

    w_Q=[Q/(Q+c0)]^gamma,      gamma>a.

The weaker assumption `2gamma>a` suffices for the next square-weight
integral, although EBI's own base-debit proof uses `gamma>a`:

    int nu_a(dQ) w_Q^2 log_+(Q/(vartheta c0))
       <=C_(a,gamma) c0^(-a)[1+|log vartheta|].    (BVE8)

This follows by Q=c0 x. The integrand near zero is bounded by a
constant times `x^(2gamma-a-1)` times the displayed logarithm, and
the logarithmic factor is integrable at infinity against x^(-1-a).
Applying Cauchy--Schwarz in the ORIGINAL Q measure gives

    int nu_a(dQ) w_Q int_(BVE2)|S_K(f)-S_K(h)|ds
       <=C k^(-3/2) c0^(-a/2)
           sqrt(1+|log vartheta|) sqrt(B(t)),      (BVE9)

where B(t) is the actual original scalar-birth density used in BVT.

In the strictly future-clock experiment it is independent of that
future copy. Average the negative moment, integrate time with psi and
age with w, and obtain

    error <=C k^(-3/2) sqrt(1+|log vartheta|)
       [int_epsilon^R w(r)r^(-1/2)dr]
       sqrt[(int psi dt)(int psi B(t)dt)].          (BVE10)

For the FFD weights the age bracket is uniformly bounded. This is a
source-relative transfer of the full unbounded intrinsic energy on
the stated nonterminal region, including its own changing entropy
tests. It is not an insertion of T into an unweighted energy estimate.

## 4. Passive labels and a bounded common potential multiplier

For the frozen-pre to passive-label step use BVT13 in place of BVE5.
The error is independent of Q before the observation. Integrating
BVE7 linearly instead of by the Q Cauchy--Schwarz step gives

    error <=C k^(-3/2) sqrt(e_alpha)
             sqrt(1+|log vartheta|)
                               int_epsilon^R w(r)dr/r. (BVE11)

Indeed `int nu_a w_Q sqrt(log_+(Q/(vartheta c0)))` is bounded by
`C c0^(-a) sqrt(1+|log vartheta|)` for gamma>a. The actual original
feature comparison e_alpha is the one in BVT13; no high-mark receiving
mean is replaced by a low-mark one.

Both comparisons allow multiplication of f_i and h_i by the SAME
bounded nonnegative output-independent potential factor z_s. Regard
z_s mu as the raw carrier in BVE4. Its upper bound H_* multiplies
the squared-feature and energy-second-moment estimates, changing
only a structural factor. This includes the actual EBI/ICT exponential
potential factor. Its own differential source and physical entrance
are retained separately.

Finally an intrinsic reserve really multiplied by epsilon_pot remains
so multiplied. BVE10--11 are then multiplied by epsilon_pot as well;
they do not create a uniform unweighted coercivity constant. On the
FFD/BVT diagonal, take vartheta to be a fixed positive power of
delta_age and choose `k=L^(-zeta)` with
`3zeta<min(1,c_p)`. The extra square root of `1+|log vartheta|`
is only logarithmic in m=log L, and both errors still vanish.

## 5. Remaining distinction

This result compares different features on the SAME current phase,
same bridge row, same Q and same observer. It does not compare the
current posterior with an entrance or receiving posterior at another
phase. In particular it does not freeze NWR's Q-dependent output
profile, move an intrinsic energy through the endpoint reset, or
pay a signed matrix term whose coefficient is independent of
epsilon_pot. The operational-to-physical carrier problem remains
where those spatial/clock changes are actually required.
