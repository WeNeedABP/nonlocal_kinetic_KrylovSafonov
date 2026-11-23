# Native posterior compression with the actual inverse-clock weight

Date: 23 November 2026. Author: `/root/proof_frontier`.
Identifier: **NSW37**.
Status: **proved weighted extension and a local-source qualification;
independent audit requested**. No full selected-current bound is claimed.

## 1. Frozen source and exact weighted quantities

Use the complete NSC37 source
`challenge_native_spatial_compression_curvature.md`, exact blob
`3c25002c75675c48ebf4cf181153d97e07787417`. Its native fields,
same-time physical coordinates, independent actual observer, labels,
posterior packet E_N, and exact one-slot marginals are retained.
The complete CFC35 and its fixed-law RTO application were read.

At age tau=T-t in (0,1], write

    Q_N=tau^(-2/sigma)V_N,
    g_N=tau^(2/sigma) kappa_N^2,
    beta_s=sigma/2,
    Lambda_tau=min{H,[c_phi/(2sigma log 2) log(1/tau)-C_x]_+}.
                                                               (W1)

Q_N has every fixed positive exponential moment and g_N has every
fixed positive moment, uniformly in t. Fix a nonnegative observer
multiplier W_N, independent of the physical prior, for which

    E[W_N exp(c Q_N)]<=C_W,
    E[W_N Q_N^beta_s]<=C_W                              (W2)

for some fixed c>0 and finite C_W. These are actual mixed moments,
not an assumption of independence between covariance statistics.

For 0<k_N<=K_(Sigma_N), define the packet mass and height as in NSC:

    A_W=E_N[W_N Pi_N(E_N)],
    M_W=E_N[W_N int_(E_N)(f_0(z)+f_1(z'))dPi_N],
    J_own=sum_i int J_i(z)mu_tilde(dz,{i}).              (W3)

The packet can depend on all of N,y,z,z', but remains contained in
the ordered opposite-label event. No covariance-dependent physical
feedback is introduced. Set ell_W(a)=log(1+log(C'_W/a)), with C'_W
large enough that this is positive for all a<=E W_N/4. Products at
a=0 are interpreted as zero.

## 2. Weighted native posterior theorem

Under these exact assumptions,

    Lambda_tau A_W
       <=2M_W+C_W tau J_own+C_W A_W ell_W(A_W).         (W4)

The proof repeats NSC before averaging. Conditional on N, the
posterior pair has the uniform exponential noise bound

    int exp(c_0[|N_0|^2+|N_1|^2])dPi_N<=C,
    0<c_0<1/4.

Choose c_0 also no larger than the c in W2. Thus the finite weighted
observer/posterior measure has

    E_N W_N int exp(c_0[Q_N+|N_0|^2+|N_1|^2])dPi_N<=C C_W.

Jensen on its restriction to E_N, of mass A_W, gives a conditional
first moment bounded by C log(C_W/A_W). Jensen for log(1+s) then
gives the displayed log-log loss. The common-velocity native barrier
and both clipping thresholds are exactly those in NSC S13--S17.

The observed-velocity receiver contributes at most

    C E[W_N r_v(N)^sigma]J_own
      =C tau E[W_N Q_N^beta_s]J_own.                   (W5)

This is legal because each sender's polynomial observation-noise
moment is integrated against its OWN exact one-slot Gaussian
marginal; only afterward is the independent observer averaged.
This proves W4, retaining every stable receiving mark.

## 3. The true inverse-clock multiplier satisfies the premises

Take W_N=g_N^beta_s=tau kappa_N^sigma. Holder and CFC give

    E[g_N^beta_s exp(c Q_N)]
      <=(E g_N^(2beta_s))^(1/2)(E exp(2c Q_N))^(1/2)<infinity,

and the same argument bounds E[g_N^beta_s Q_N^beta_s]. All constants
are uniform in t, native alpha, H and the classical stage. Therefore

    Lambda_tau E[g_N^beta_s Pi_N(E_N)]
      <=2E[g_N^beta_s int_(E_N)(f_0+f_1)dPi_N]
        +C tau J_own+C A_W ell_W(A_W).                 (W6)

An additional fixed factor exp(lambda B_N) is also allowed by EAM37,
`potential_exponential_amplitude_and_normalized_kernel.md`, exact
`6310333648762c0d8f04c90a8b4b7fed6f3e59bc`, and its matched audit
`d67d1799976c17bfd507d7a5a25892e9234c7f4c`. Apply Holder with fixed
exponents to g_N, exp(lambda B_N) and exp(c Q_N). No mixed exponential
exp(B_N g_N) is used or supplied.

For the normalized kernel k_N/m_N, its posterior is unchanged and
its pair measure is exactly Pi_N/m_N. The same theorem applies with
W_N replaced by W_N/m_N. Since m_N^(-1)<=exp(gamma B_N), EAM and
the preceding fixed-exponent Holder argument verify W2. This is an
integrability statement, not a sign statement about normalized copy.

## 4. What this pays in a declared current component

If E_N has height sum at most m_*, then M_W<=m_* A_W. Consequently

    [Lambda_tau-2m_*-C_W ell_W(A_W)]_+ A_W
                                      <=C_W tau J_own. (W7)

Whenever the untruncated bracket Delta is positive, this gives
A_W/tau<=C_W J_own/Delta. In particular a current contribution already
bounded by C E[kappa_N^sigma Pi_N(E_N)] is absorbed by a declared
source reserve c(R/H)J_own if Delta is a sufficiently large structural
multiple of H/R. This is a conditional comparison of two displayed
quantities, not a claim about the sign of the complete current.

The elementary loss-to-pair passage is legitimate for a hard label:
if r_N(y)=E[I|y,N], then at fixed I,y

    (I-r_N(y))^2<=E[(I-I')^2|I,y,N].                    (W8)

Thus a nonnegative one-slot adverse multiplier bounded pointwise by
C kappa_N^sigma is controlled by the corresponding ordered opposite
posterior pairs, with both orders included. If one further localizes
the pair by its heights, the complement must still be kept. W8 does
not bound the signed weighted-kernel cross or the actual covariance
copy unless that full component has first been placed under the
stated multiplier. The correction from an affine cap contrast to a
hard label is a separate already identified source/error calculation.

Even with W7, a sufficient absorption generally requires
log(1/tau) substantially larger than H/R, after the packet height
and noise losses. NSC/NPG do not place every possible first zero in
that regime. No early-age propagation or closing inequality follows.

## 5. Local ambiguity penalties have a different source weight

The following algebra is useful for the proposed local cutoff, but
does not remove its complete-current obligation. Let

    g_i(h_i)=(1-h_i/L)_+^2,
    omega=(g_0(h_0)+g_1(h_1)-1)_+,
    h_i>=0.

Then

    omega>0 implies h_0+h_1<L,
    omega<=min(g_0,g_1)<=(L/2)|g_i'(h_i)| for each i.    (W9)

The first implication follows from g_i<=1-h_i/L when h_i<L;
positivity of omega already forces both heights below L. For the
second, omega<=g_i since g_j<=1, and
g_i=(1-h_i/L)^2<=(1-h_i/L)=(L/2)|g_i'|.

However the localized source coefficient at sender z has the form

    |g_i'(h_i(z))| J_i(z)
       int k_N(y-z) P(I'=1-i|y,N)dy.                   (W10)

NSC's receiving proof instead puts an extra polynomial of the OWN
whitened noise inside this y integral. Its exact marginal argument
pays this by BARE J_own; it does not identify that larger bound with
the local reserve W10. The distinction persists even though W9
provides enough height derivative for each positive packet slot.

For orientation, if 0<=a(y)<=1, K is a Gaussian, N is its whitened
noise and A=int Ka, a direct Gaussian tail split gives for p>0

    int K a(1+|N|)^p
       <=C_p A[1+log(C_p/A)]^(p/2).                    (W11)

Take the split radius squared to be a sufficiently large multiple
of log(C_p/A); the interior and Gaussian tail give the two terms.
This bound does not have a uniform constant times A. For two widely
separated equal Gaussian atoms, at one fixed source the opposite
posterior probability a concentrates its ambiguity-weighted output
near the midpoint. Its own whitened noise is then of order the
separation D, while A is of order exp(-D^2/8)/(1+D). The ratio in
W11 is of order D^p. This is a static observation calculation, not
an assertion about an actual native prior or its current.

Therefore the complete local-source proof still needs to handle that
same ambiguity-weighted noise or exploit the retained decision and
copy terms. W4--W7 are rigorous resources with their declared BARE
actual curvature budget. They must not be promoted to an already
proved comparison with W10.
