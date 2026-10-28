# Interface audit of the square-Dini Hölder corollary

Date: 28 October 2026. Reviewer:
`/root/entropy_approximation/square_dini_audit` (an actual separate worker).

CANDIDATE_VERSION: `entropy_approximation_square_dini_holder.md`, Git blob
`33be1fbd4882c82c9ad125709b199092016940f8`. This updates the original
review of `352f3060939578de1d19f0e55d53ea41b0f115c7` by checking the
added strict-enlargement example in EDH6; the theorem proof is unchanged.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read and reconstructed EDH1--EDH6;
previously reconstructed all of the new EAD entropy proof and the EAO
fixed-prior obstruction. Read the entire inherited HHC corollary and its
closure audit to check the exact interface being used.

SCOPE_CHECKED_AND_NOT_CHECKED: the new additional kernel class, its
representative/extension/cutoff/scaling invariance, the EAD application to
explicit original-coefficient processes, and compatibility with every
input of the inherited HHC3--HHC5 closure; also the strict coefficient-class
enlargement example added in EDH6. The detailed CB/NB geometric
covering and tail proofs are retained as inherited dependencies; this
review did not independently reopen every underlying CB/NB source or
the external covering theorem. It does not claim an unrestricted estimate.

VERDICT: NO_GAP_FOUND in the new interfaces and the stated corollary with
its explicit inherited geometric dependencies.

## 1. The factorized summand need not be elliptic

EDH correctly assigns the original lambda/Lambda bounds only to the full
multiplier. Finite square-Dini remainder nevertheless forces R_H>=lambda:
if R_H<lambda, then r=k-<b,c> >=lambda-R_H almost everywhere at every good
base, so its squared integral against |w|^(-d)dw diverges. Thus the norm
balancing used in EDH3 is legitimate. This is a consequence of the added
remainder hypothesis, not an unwarranted lower bound on the summand.

Fubini gives a full-measure set of bases with the factor representation
and finite increment norm. Replacing the total multiplier by lambda at
all bad bases, and adding the scalar factor there, leaves residual zero
on the bad set. Increment-null repairs at every good base do not change
any actual generator. Representatives of the factors may be norm-clipped
and evenized as in inherited HHC2. Their almost-everywhere representation
is preserved; the repaired total kernel satisfies the pointwise bounds
and symmetry used for the actual process.

## 2. Cutoff and scaling preserve exactly the quantities EAD requires

After balancing, the extension factors have squared norms bounded by
R_H+lambda. The additional cutoff coordinate yields squared norms bounded
by R_H+2lambda. Consequently the norm product stays uniformly bounded,
while r_delta=r_ext 1_(|w|>=delta) has no larger square-Dini norm. The full
cutoff multiplier remains in [lambda,Lambda]. No factorized substitute
generator has been introduced.

At velocity scale ell<=1, substitution u=ell w gives

    integral_(|w|<1)|r(ell w)|^2|w|^(-d)dw
       =integral_(|u|<ell)|r(u)|^2|u|^(-d)du<=D^2.

The globally bounded remainder pays the exterior nu tail. Hence the
actual EAD remainder budget is uniformly bounded on each normalized
physical interval, for every cutoff and starting point used by HHC.
Time shifts, Galilean shifts and reflected spatial transport only
compose the base variables; no factor or remainder norm changes.

## 3. The actual-law and a.e.-equation interfaces are paid

For each positive cutoff, the same additive small-jump process and finite
accepted-proposal recursion used in HHC constructs the law with exactly
the original cutoff coefficient. Its future independent driving noises
give time-inhomogeneous strong Markov restart. Initial normalized-box
moments and stable upper bounds meet EAD's hypotheses uniformly.

The EAD entropy bound supplies both quantities needed by HHC, with the
new constants allowed to depend on D and R_H:

    occupation(A)<=L|A|+C/log L,  L>1,

and the corresponding projected modulus before bounded-velocity exit.
The full-phase bound annihilates every joint Lebesgue-null base set,
including those created by representative and essential-bound repairs.
The projected bound retains physical time. Stopped laws use domination,
so no killing entropy term is omitted.

For one fixed compact-velocity classical test G, centered differences
give the original-to-cutoff operator error C||D_v^2G||delta^(2-sigma).
The positive time correction pays it. Exceptional bases have zero
occupation under the very law used in the comparison. Delta is sent to
zero for each fixed test and finite configuration; no uniform Hessian
bound over all solutions is asserted or needed.

## 4. Exact inherited closure dependency

Reading HHC3--HHC5 confirms that after the entropy input, the remainder
of that proof uses only: the full stable upper/lower characteristics,
the quantitative projected occupation modulus, the full-phase null-set
property, strong Markov restart, and the just-described classical
comparison. Each is supplied above. The new coefficient class is preserved
under the small kinetic dilations used by the inherited tail iteration;
velocity-tail clipping changes the function, not the coefficient.

Accordingly the same growth, covering and tail argument yields the same
Euclidean interior domain and a positive exponent with constants now
depending additionally on R_H and D. No step of that interface requires
the full coefficient itself to have a Hilbert factorization. A complete
fresh reconstruction of the old geometric chain is outside this scoped
review and remains recorded in its earlier source/audit files.

## 5. Added strict-enlargement example

The logarithmic intervals (-n-2^(-n),-n) are disjoint and have lengths
2^(-n). Hence the full-amplitude remainder on their radial annuli has
square-Dini norm at most epsilon^2 |S^(d-1)| sum_n 2^(-n), uniformly at
every base. The full multiplier remains even and in the same fixed
positive ellipticity interval. Its scalar summand a_0 supplies the
bounded Hilbert factor required by EDH.

For any exact bounded Hilbert representation of the FULL multiplier,
normalize logarithmic measure separately on each annulus and average its
increment vector to c_n. The average always satisfies ||c_n||<=C,
regardless of the shrinking width. Pairing its physical vector with the
n-th mean-zero Rademacher function on the compact product cube yields
<u_n,c_n>=epsilon. Therefore ||u_n||>=epsilon/C for all n (the case C=0
is already impossible). Vector Bessel instead gives sum ||u_n||^2<=B^2.
This contradiction proves there is no bounded full Hilbert factor.

All annuli have positive measure. Countable Fubini makes the argument
valid for almost-everywhere representations and, with time-dependent
factors, separately at almost every physical time. Thus the example
strictly enlarges the coefficient class; it is not merely a change in
the numerical value of a pre-existing factor norm.

ISSUES: no material new-interface issue found. The all-order theorem is
only for the explicitly added square-Dini/Hilbert class. The exact target
does not provide that decomposition or either extra parameter.
