# Independent audit of the native scalar rectangle passage

Date: 20 November 2026. Reviewer: `/root`.

Candidate: `notes/duality_native_scalar_rectangle_passage.md`, exact blob
`97725f5aba90a47abb6f12a175cf5fc1ebc954b5`.

**Verdict: NO_GAP_FOUND in the stated uniform-family corollary.** This is
conditional on its exact inherited native/classical family, not a fresh
proof of that family's extraction from failure of the target theorem.
The positive conclusion is that no limiting rough process or limiting
Stein filtration is needed for the scalar contradiction route. The strict
signed history/coarse inequality remains unproved.

## Read sources and limiting scope

The candidate was read completely. I independently read complete ZBU32
`13364903477669cc33c67f721b252a011b191c57`, ODP32 v1.1
`9edd85a43b8cd33bbb186cfeefc1c6de509875ac`, ZDH32
`5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78`, and the ZDH audit
`f0bdedf6d0fd5249df991880470d19b92fd414cc`. I also read the complete
coarse receiver note `36b1a461c0824f4f059e242860432b857ba2de07` and had
independently reviewed the actual finite-classical rectangle
`3aa482f97817125853f450fc2328b3b786653d7f` and its source/clock inputs.

ODP preserves the original W drift pointwise up to a deterministic error
on each finite source box. Its analysis-only entrance bit does not enter
the row selector. Testing a fixed ODP law with new power features therefore
retains the source bounds; it does not import an optimization gain for a
different posterior functional. The new corollary makes precisely this
distinction.

## 1. Exact growing-box classifier

The classical approximation satisfies |W_j-U_alpha|<=delta_j on the
2R_j box, while the added height cutoff E_j contains +delta_j. Therefore
on the receiver box R_j, for both signs, that constant cancels the possible
approximation error in the LOWER height bound. Nonnegative remaining
cutoffs only improve it. Using G_i>=-c0 alpha and global H_i,j>=0 gives

    H_0,j>=clip(U_alpha)/alpha-c0,
    H_1,j>=(1-clip(U_alpha))/alpha-c0.

Clipping preserves the native same-time modulus. These inequalities are
uniform in j and in the growing box size; there is no surviving additive
delta_j/alpha in the classifier.

An alive sender lies in the half-box. A velocity receiver can leave the
larger box only through a displacement at least R_j/2. The already checked
full mirror endpoint moment gives the literal retained-tail probability
C R_j^(-ell) r^(ell/sigma), ell<sigma. Its dr/r integral is finite and
tends to zero with j, including the elementary risk logarithm. The argument
does not discard large receiving jumps or multiply a fixed uncontrolled
incoming-tail mass by an expanding logarithmic age window.

## 2. Fine and history limits need only numerical estimates

At epsilon_alpha=alpha^(sigma K), the logarithmic age Z_alpha is
K log(1/alpha). Hence alpha Z_alpha tends to zero, and the entire fixed-R
window lies in the previously proved native classifier range for small
alpha. The unweighted fine face is bounded by a constant times
(1+tau Z_alpha)^(-p)+exp(-d Z_alpha), which vanishes. No inverse power of
epsilon_alpha multiplies this face in the new signed rectangle.

The actual and frozen incoming histories are estimated on every finite
classical law first. Their explicit dominating certificate is

    (C/b) integral psi(t)dt
       integral_z0^infinity [(1+tau z)^(-p)log(e+tau z)
                                  +(1+z)exp(-d z)]dz.

It is finite for p>1. The outside-receiver correction vanishes in the
fixed-alpha j limit. One may therefore take scalar limsup in j, followed
by alpha, without identifying any limit of the conditional height
martingales or their original row kernels. This establishes uniform
numerical bounds, not convergence of those stochastic objects.

## 3. The common past-clock core premise is actually supplied

Write m_i(omega) for the conditional live raw mass of initial bit i in a
fixed large phase core, given the past clock. Its total conditional initial
mass is p_i, because the entrance bit and exogenous clock are independent.
Uniform upper-row maximal moments, with vanishing true exits, make
E[p_i-m_i] as small as desired by choosing that core once. Markov's
inequality and a union bound then give ONE past-clock set of positive
probability on which both m_i>=p_i/2. Two separate favorable clock events
would not suffice; the candidate constructs the common event correctly.

The own-height numerator on that event is bounded by its unconditional
nonnegative stopped height, hence by 2delta_j/alpha+A_j t. The strictly
future two-mark observation event is independent of this CURRENT height.
The common output measure has mass proportional to the event probability,
and its height numerator has the same factor. Thus that probability cancels
only from the height denominator, while remaining in the coarse numerator.
The lower bound keeps b^sigma R^(2+2sigma), the overlap normalization
2^(-1/k), and the physical integration factor R. This checks N10--11.

## 4. The exact scalar gate

Choose R so that p tau A R<=1/8 and gamma=1/(4R). At sufficiently large
j for each fixed alpha, the absorbed coarse coefficient is at least 1/2.
The actual total feature mass tends to one after alpha, and the true exit
and deterministic source-excess allowances vanish in the stated j limit.
The finite-family inequality therefore gives N13. Keeping the favorable
reserves inside the same signed package gives the more useful N14:

    C_*/2 <= 2^(-1-1/k) R exp[-T/(4R)]
       + limsup_alpha limsup_j
           (C_act H_act + C_heat b H_old - P_alpha,j).

P_alpha,j is the actual sum of the positive Fisher, source, entrance and
physical-source reserves. It is not replaced by a reserve from another
law. The initial age face is favorable and may be discarded. All quantities
remain finite-stage numbers; scalar liminf/limsup suffices. A uniform upper
bound for this exact signed package below the displayed positive coarse
quantity would close the contradiction. The current absolute history bound
does not provide it.

## 5. Separate Hellinger cap order

The cap-first device is correctly a conditional interface for a finite-cap
Hellinger rectangle. Jensen and the uniform ENDPOINT cap error yield an
endpoint-classifier error d_M even though no uniform conditional-height
bridge cap rate is available. Hellinger then costs O(sqrt(d_M)log(e/d_M))
in its risk-log history. At each fixed alpha the age carrier has finite
mass, so M may be sent to infinity after j. Fixed M bounds the first
variations and makes the true exit debit vanish in j. The actual M-dependent
separation floor is retained until M is removed. Thus the valid order is
j, then M, then alpha in that variant; it is not silently identified with
the finite-k cap-removal order.

This paragraph does not certify the missing Hellinger finite-cap rectangle
or a strict source-relative communication bound. It verifies the numerical
passage once that exact finite-cap inequality is available.
