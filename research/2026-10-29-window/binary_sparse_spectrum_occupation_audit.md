# Independent audit of sparse spatial-frequency occupation

Date: 2026-10-29. Reviewer: /root/binary_current.
Frozen candidate: trace_sparse_spatial_spectrum_l2_occupation.md (SSL),
Git blob 2ce2af72ccc25d52b785d25f0bb48de3905348af.
Verdict: **NO_GAP_FOUND in SSL1--6 and their stated actual-law scope**.

I read and reconstructed the complete candidate. I also reread the complete
GFD source, ../2026-10-28-continuation/general_closure_spacetime_fourier_decay.md,
efcc403996c11ec64ed7254e4ba93ea088fe686f. CFU's exact actual characteristic and
killed-frequency representation at 316e2ecae8f709b4aeb392beafb5d2961febe594 was
independently reconstructed in my earlier binary_audit_cosine_shell_uniqueness.md,
d2fa44746bc303c2d29e8b1b46886acbc3e478db. Its hypotheses and GFD's explicitly
imported PTC velocity-concentration input retain their existing scope.

## 1. Exact shifts and balanced carries

For odd B, the balanced digit d has |d|<=(B-1)/2. In the carry c=Bq+d,
|c|>=B|q|-|d|>=|q|+|d| whenever q is nonzero. Carrying therefore cannot
increase the total number of signed power shifts. Iterating terminates
in the finite balanced expansion, including negative integers. Conversely
its digits provide a word of that length. Thus ell_B is the actual word
metric, with repeated shifts and cancellations already accounted for.

A prefix of an r-shift word lies in A_r=B{k:ell_B(k)<=r}. Its current
spatial frequency is xi plus that prefix, so its magnitude is at least
d_r(xi). The set is symmetric. This conclusion holds even if a prefix
uses a huge power and a later shift cancels it. A_r is a discrete subset
of B Z, and nearest-point distance is well-defined.

## 2. The reduced-hazard inequality is an exact word estimate

On a free segment of length Delta and constant spatial frequency xi_l,
minimizing int_0^Delta |eta_l+u xi_l|^sigma du over eta_l puts the zero
of its affine argument at the midpoint. This is valid for every sigma>0:
one may differentiate the integral over a translated interval to get
|b+Delta|^sigma-|b|^sigma, which changes sign at b=-Delta/2. Convexity
of |b|^sigma is NOT being assumed when sigma<1. The minimum is exactly
|xi_l|^sigma Delta^(1+sigma)/(2^sigma(1+sigma)).

The lengths of the r+1 flights sum to L. The function Delta^(1+sigma)
is convex, so their sum is at least L^(1+sigma)/(r+1)^sigma. Combining
this with every prefix's lower frequency d_r gives SSL3.1, independent
of all velocity frequency shifts and all sawtooth reset phases.

Now q=epsilon/a0 and vartheta=(1-q)/2. The original absolute word density
is the product of accepted intensities epsilon ell_j/2 and the total
free attenuation exp(-A). After factoring out exp(-vartheta A), the
remaining factor has total hazard (1-vartheta)a0 c_sigma|eta|^sigma and
the ORIGINAL accepted intensities. This is a genuine killed process:

    (1-vartheta)a0-epsilon=(a0-epsilon)/2>0,

and sum_j ell_j<=c_sigma|eta|^sigma. At every event its chance of a
continuing accepted shift is at most qbar=2q/(1+q)<1. Therefore the
probability of exactly r accepted shifts followed by survival to L is
at most the probability of at least r accepted shifts, which is at most
qbar^r. Event times may depend on previous frequencies; conditional
iteration is sufficient, so independence of those events is not required.

The reserved attenuation is bounded for every r-word by the same
exp[-c_a d_r(xi)^sigma/(r+1)^sigma] when L>=a. It can therefore be
pulled outside the integral over all such words. This proves SSL3.2
without an uncontrolled word count. The initial characteristic is used
only through its modulus bound one. In particular a deterministic phase
anchor is covered, and no Haar orthogonality is hidden in this step.

Finite heads have fewer possible shifts than A_r. The identical bounds
hold before taking the CFU limit. Alternatively CFU's geometric accepted
count justifies reading the exact infinite killed-word law directly.

## 3. The real-frequency convolution envelope is summable where needed

Replacing exp(-c distance(xi,A_r)^sigma/(r+1)^sigma) by the sum over all
points of A_r only increases it. Tonelli is legitimate because every
term is nonnegative. In the resulting sum, a point m appears precisely
for r>=ell_B(m/B). Splitting qbar^r into two factors of sqrt(qbar)^r
correctly gives one weight sqrt(qbar)^ell_B(m/B), while leaving the
other geometric factor to pay the residual real frequency xi-m.

Let p=sigma/(1+sigma). For u>=1, split the remaining r-sum at
r+1 approximately u^p. Below the split, u^sigma/(r+1)^sigma is bounded
below by a constant times u^p; above it, the geometric tail is bounded
by another stretched exponential in u^p. The bounded geometric sum
on the first part avoids an extra power of u. This proves SSL4.1 with
structural positive constants. Values u<1 are harmless.

The resulting envelope G_a is defined on the full real line. Although
its weights need not be summable over all lattice points, G_a(xi) is
finite and uniformly bounded: the weights are at most one and the
translated stretched-exponential sum over B Z is uniformly bounded.
Only its polynomially weighted integral is used next.

## 4. GFD's independent-pair bound supplies the missing frequency decay

GFD4 applies to two independent copies of ANY actual initial law.
Their difference has doubled stable bounds; phi=1 and a nonnegative
smooth time cutoff yield a bound on int_J |hat mu_t(xi,0)|^2 dt with
no cancellation in t. Its exponent gamma is structural and does not
require an initial velocity moment. This is the specific GFD conclusion
used in SSL5; a time-Fourier cancellation estimate would not suffice.

Taking the geometric mean of that bound and |J|G_a(xi)^2 yields the
nonnegative integrable candidate (1+|xi|)^(-gamma/2)G_a(xi). Translation
of a stretched exponential obeys

    int (1+|xi|)^(-gamma/2) exp(-c|xi-m|^p) dxi
       <=C(1+|m|)^(-gamma/2).

For example split at |xi-m|<=|m|/2; use the comparable polynomial
factor on that set, and the stretched-exponential tail on its complement.
The finitely bounded m range is absorbed into the same constant.

If k's highest nonzero balanced digit is j, then
|k|>=B^j-(B^j-1)/2=(B^j+1)/2. The exact weighted digit count is
(S_B(r0)-1)S_B(r0)^j, with S_B(r0)<= (1+r0)/(1-r0), independent of B.
Thus B^(gamma/2)>S_B(r0) makes the level sum geometric. Taking a larger
fixed odd B satisfies this while retaining all earlier class assumptions.
This argument pays balanced carries and real frequencies, rather than
only a sparse list of integer Fourier coefficients.

The spacetime Fourier-square integral is therefore finite. Plancherel
in x, followed by identification against compact smooth tests, gives
the actual L2 density of dt Law(X_t) on J. It is a statement about
occupation and almost every deterministic time, not every time.

## 5. Strong finite-head convergence and scope

The same integrable majorant gives uniform tails of the integrated
Fourier-square norm. CFU supplies finite-head convergence of the actual
paths. Position evaluation is continuous at every deterministic time,
so their real spatial characteristics converge pointwise. Bounded
convergence on compact (t,xi) sets and the uniform Fourier tails imply
strong L2 convergence of the characteristics, hence of the spatial
occupation densities. For a fixed tight initial family, actual path
tightness makes the spatial probability tails uniformly small; compact
Cauchy--Schwarz plus those tails gives the claimed strong L1 convergence.
No entropy convergence or total-variation smoothing at each time is used.

The mathematical novelty is a fixed sparse-frequency proper-class
occupation estimate, uniform from arbitrary initial anchors and through
finite heads. It is compatible with singular spatial endpoint laws on
a dense null set of times. It does not imply the unrestricted Holder
target, and it does not by itself establish a classical Holder theorem
uniform under arbitrary rescaling of that class. Those distinctions are
explicit in the frozen source and are retained in this audit. Historical
claims concerning singular phase occupation and the separate RSH theorem
keep their own source provenance; they are not newly established here.
