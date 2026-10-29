# Independent audit of the bounded-tilt posterior KL comparison

Date: 2026-10-28. Reviewer: /root/counterprobe.
CANDIDATE_VERSION: row_binary_relative_entropy_comparison.md,
Git blob d81d66e5fba09a724b9f4c8ea0474f774643ae01.
The initial version fb4ea0b77c08d3dd65ba098833a05a53d92fd73d was read
in full; the final residual-versus-full-coefficient clarification was
reread at the frozen version above.
VERDICT: NO_GAP_FOUND in BRC1--3's stated auxiliary scope.

Read BRC completely and reconstructed the mixture identity, zero-support
case, Bernoulli remainder, radial payment and interface to BSD. BSD source
ca96985393c1a2d8a17ab3f3d6b46e28175bf24c was independently audited in
row_binary_shannon_dini_interface_audit.md, blob
4c5e58f791573ef9269cb23f49c4ae0901cbfac0.

For A=2/theta, A R-P is coordinatewise nonnegative because R>=theta P.
Its total mass is A-1, so S=(AR-P)/(A-1) is a probability vector. Expanding
all logarithms proves the displayed weighted KL identity; the Q terms
cancel using P+(A-1)S=AR. Dropping (A-1)KL(S||Q), and using
S-R=(R-P)/(A-1), gives exactly
    KL(P||Q)<=A KL(R||Q)
       +(1+1/(A-1)) sum (P-R)^2/R.
When Q has zero coordinates, use a positive probability regularization of Q
and pass to the extended inequality. P and R have the same support under
the two-sided tilt bound, so the chi-square remainder is well-defined.

For the binary coefficient tilt, each branch coefficient lies in [m,M],
and the total coefficient a also lies there. Therefore the two posterior
coordinates are comparable with theta=m/M. In particular
r(1-r)>=theta^2 b(1-b). Since
|r-b|=|e|/a<=((Lambda-lambda)/m)b(1-b),
the stated chi-square remainder is at most a structural constant times
b(1-b). This remains valid when b is zero or one by the common-support
convention. No receiving-posterior lower bound enters the estimate.

The large increment range has stable measure C/h at cutoff h^(1/sigma).
Multiplication by p a and integration therefore pays the comparison error
by C D_h/h. The small range already has the ordinary posterior in BSD.
BRC2.1 follows, and BSD's nonnegative energy bound gives BRC2.2. To retain
the auxiliary positive energy at the same time, multiply the BSD bound by
A>=1; this changes only structural constants. H log2 is absorbed by
H(1+log(1/H)).

The coefficient in the displayed J_actual is the extracted residual
posterior a=E[k-c|observation]. This is exactly the quantity defined in
BRC, and a>=lambda/2. The energy with no coefficient, or with the full
posterior E[k|observation]=a+c, is comparable by structural constants.
Thus the wording about full original-kernel energy is valid in its
claimed boundedness sense, without an equality between a and E[k].

No negative power of h is gained. The conclusion is a finite ordinary
posterior KL energy across all radial scales, with vanishing microscopic
scale tail. It neither proves a fixed-scale smallness nor excludes the
spatial label or the signed reveal boundary.

