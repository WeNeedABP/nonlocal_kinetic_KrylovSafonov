# Independent audit of the binary central-screen complement bound

Date: 24 November 2026 UTC. Reviewer: /root/current_transfer.
Candidate: reserve_binary_central_screen_full_current_bound.md,
exact Git blob **866fb77685e0fe0ae237c62b22a94a3d1afb7bb4**.
Verdict: **NO_GAP_FOUND in the stated finite-prior complement-current
bound and its sufficient exponent condition**. This is a written
mathematical review, not formal verification. It supplies neither
the rare color's Fisher bound nor an actual native history.

I read the complete candidate and independently checked its estimates
against the complete QSE source
ffc8eb9089f566b50757e9585d72eb0c371b3139, read earlier in this run.
I also read the complete MRS diagnostic
63f163affbac696f8a199e5fdafab0bc5359dc3a before this audit. The present
proof uses the actual source optimum of the declared finite prior;
none of its estimates assigns a freely chosen source amplitude to
a physical receiver.

## Uniform source and receiver bracket

The central common atom shares the rare atom's physical projection.
Therefore its Gaussian ratio to the rare source depends only on
the transverse coordinate. For the power 1-p, integration against
the Gaussian centered at ANY common-sheet point gives exactly
exp(-(1-p)b^2/2) times (w/u_*)^(1-p). Since w=1/k and k^p is
bounded, this is O(1/k), uniformly on the whole physical line.
The bound does not assert that the ordinary rare posterior itself
is merely polynomial; it estimates the actual negative-power test.

The lower colored-array bound A_1>=t_min^m P_c and its upper
bound A_1<=t_max^m P imply the two needed bounds for B. At the
maximum old source, the canonical equation yields t_max<=1/c.
At the minimum old source it gives
1<=t_min(c+C/k^2), with the direction shown in the candidate.
Thus every old source lies in [ell_k,1/c]. The same B bounds,
evaluated in the increasing receiver equation, bracket every
canonical common-sheet receiver by that same interval. No old
optimality equation has been imposed on a new independent prior.

## Logarithmic Gaussian estimate and nonlinear response

The line restriction of a positive Gaussian convolution satisfies
(log B)''>=-1/p. Its global log oscillation L then gives
|(log B)'|^2<=2L/p by optimizing the semiconvex lower bound over
the whole line. The exact Gaussian translation moment in B9 gives
the tail bound for the tilted physical coordinate; integrating
that tail after the cutoff sqrt(2p(L+1)) proves the second-moment
bound C p(L+1). Consequently
|(log B)''|<=C(L+1)/p. All the required moments are finite by this
same argument. The constant size of B never enters the estimate.

The uniform receiver bracket gives
L<=C[(p k^2)^(-1)+k^(-1)]. In the notation of B13, direct
differentiation gives exactly

    q'(t)=[(m-1)(1-t)^2-t^2]/[t+(m-1)(1-t)]^2.

Since 1-t is comparable to 1/k and p k tends to zero, the bounds
q<=Cp and |q'|<=C(p+p^2 k^2) follow. Combining them with the
logarithmic estimates gives

    |t'|<=C sqrt(pL)<=C/k,
    |t''|<=C[1+(p k^2)^(-1)].

For H(t)=k[p t(1-t)+(1-t)^2], the exact derivative is
-kp-2k(1-p)(1-t), bounded by a constant on this near-one bracket;
H''=2k(1-p). Hence its range is O(k^-2) and its second physical
derivative is bounded as in B14. The full stable integral of
min(A,Bh^2) is C A^(1-beta)B^beta, giving B16 without deleting
the singular small marks or any far receivers.

## The observed-power term uses its actual small deficit

The deficit t_max^2-R_1^p is nonnegative and at most one on the
entire output space. Since theta^p>=theta for theta in [0,1], its
Gaussian mean at a common-sheet center is bounded by the source
bracket width plus the ordinary rare posterior. The latter is
bounded using the half-power Gaussian moment
sqrt(w/u_*) exp(-b^2/(8p)), uniformly in the common physical center.
This proves a global common-sheet deficit O(k^-2).

For a standard Gaussian X and 0<=F<=1 with E F<=A, split at
|X_1|^2 comparable to log(e/A). The bounded-density Gaussian tail
then gives E[(1+X_1^2)F]<=C A log(e/A). The outer Gaussian second
derivative is p^-1(X_1^2-1)K, so B18 follows. Here F is the fixed
old output deficit; it is not differentiated as the receiving
center moves. The range and this second derivative give B19 and
its stated stable integral. The proof permits arbitrary dependence
of F on the transverse Gaussian coordinate.

## Original row, off-target source and full tails

At each common source the native target remains one at every
common-sheet receiver, so its material subtraction is zero and
the complete slot current is the raw influence increment. The
candidate bounds its absolute PAIRED increment; source evenness
therefore permits its integration under any bounded even q,
without a favorable rough-row sign assumption.

At the rare source the native target and material price are zero.
On its genuine zero collar the current is only the observed J
increment. Bounded output and the outer Gaussian derivative give
the full bound C/(k p^beta) after multiplying by the actual rare
mass 1/k. On the remaining true receiving tail the matched raw
test is O(k); its rare mass cancels that factor and leaves the
declared O(R^-sigma) cost. The same cancellation gives the stated
rare native-energy bound. A later common-sheet compactification
has a separate O(k R_outer^-sigma) debit, correctly retained in
the candidate rather than silently identified with zero.

Finally the three non-tail ratios to k^beta are exactly

    k^(beta-2),
    p^(-beta)k^(-2-beta)log(e k)^beta,
    p^(-beta)k^(-1-beta).

All tend to zero under alpha>beta/(1+beta). The first does so
for every beta in (0,1), and the last condition also implies the
strict exponent required by the middle ratio. This is a sufficient
parameter regime for the complement estimate, as stated.

The candidate properly stops short of a complete static obstruction:
the rare color must still be evaluated on the same prior, and all
compactification errors must be chosen on that same configuration.
Even a resulting static obstruction would not by itself provide
the original temporal native history or refute the PDE target.
No correction to the reviewed bytes is requested.
