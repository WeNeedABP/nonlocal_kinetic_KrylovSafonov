# Root audit of the exact fine-principal backward remainder

Date: 2026-11-16 UTC. Reviewer: /root.
Verdict: **NO_GAP_FOUND in FPR26 v1's stated quantitative isolation.**
This is a scoped written mathematical review, not formal verification.
The sufficient remainder estimate FPR16 remains OPEN.

Frozen source:
`notes/challenge_principal_residual_fine_backward_remainder.md`,
`2f5c19ac4d4d4bbb672aa7bbfbd602f36d7479e2`.

## 1. Actual field and ground conjugation

I read the complete source and reconstructed each displayed identity.
The input is one actual NLA smooth stage, its already existing common
backward harmonic U, and the same source parent measure. It is not a
new solution of a truncated equation. For e_i=|U-i|, e_0=U and e_1=1-U
are both harmonic. The exact conjugation of F_i=g e_i yields
(partial+A_0)F_i=-(L_b-V_g)F_i. The sign of the Duhamel integral in
FPR6 is therefore positive. The future semigroup in that identity
is deliberately constant-reference, while the field is still actual.

On a finite symmetric mark annulus,
L_b(g e_i)=g L_b^g e_i+e_i L_b g. Original evenness can be used on
L_b g, but not on the natural residual itself. The bounded-shift
second-derivative estimate for the Student g gives the stated
rho^(2-sigma) g bound. The canonical natural drift is retained
through the symmetric-PV formula. The identity Delta e_i=(1-2i)Delta U
proves that the two fine remainders are exact negatives; the source
trace of their squared derivative is uncolored.

## 2. Coarse tail and pointwise initial-velocity smoothing

On rho<=|w|<=1, shifts of g are uniformly comparable and the mark
mass is O(rho^(-sigma)). On |w|>1, the receiving term is paid by
the full Student convolution estimate. Thus the coarse forcing
envelope C rho^(-sigma) g includes the whole physical tail.

The source invokes the same Gaussian subordination score already
checked in FNT. Initial-velocity differentiation acts in the kinetic
direction (h e_j,e_j). Its squared score has expectation O(h^(-2j/sigma)).
After Jensen, integration in the starting velocity translates g^2
and gives its fixed integral even when score and noise endpoint are
correlated. This proves the needed estimate at every starting x;
no parent spatial density is inserted. Integrating h^(-gamma/sigma)
is legitimate precisely for gamma<sigma. The fixed separation Delta
therefore gives the uniform H^gamma bound in FPR11.

At a fixed NLA stage the field has the individually finite smooth
jets required by pointwise Dynkin/Duhamel. They justify the formula
but do not enter its coarse uniform estimate. Atomic source parents
are consequently allowed.

## 3. Frequency splitting and exact powers

The low velocity frequencies of F_i cost N^sigma ||F_i||_2^2.
Since 0<=e_i<=1, ||F_i||_2^2<=Z int eta e_i, and the integrated
cost is N^sigma delta. On high frequencies substitute only the
exact identity F_i=G_(rho,i)+R_(rho,i). This gives the factor
2 N^(sigma-2gamma) on G and factor 2 on the retained remainder
half-energy. There is no hidden estimate of R by G.

Before symmetrizing the complete ground energy, q is bounded
above by Lambda. The constant-row ground identity then controls
the actual receiving work by the fractional energy of g e_i
and a bounded potential times its L2 error. This justifies
FPR14 without falsely symmetrizing the variable row.

For epsilon=delta/M, gamma=3sigma/4, N=epsilon^(-1/(2sigma))
and rho=epsilon^(1/(16sigma)), the first two exponents are,
respectively, epsilon^(1/2) and epsilon^(1/4-1/8)=epsilon^(1/8).
The last delta term is absorbed for epsilon<=1. The bound is
therefore exactly

    E_src <= C M epsilon^(1/8)
                + C mathfrakR_(epsilon^(1/(16sigma))).

If delta=0, smoothness and strict positivity of eta imply that
the receiver field is its bit on the entire velocity fiber at
almost every source point, so its jump energy is zero. No
undefined epsilon cutoff is needed.

## 4. The two explicit limitations are valid

At one fixed stage, the smooth weighted jets imply a fine
forcing envelope C_j rho^(2-sigma)g. Its reference half-energy
score is h^(-1/2), integrable in time, yielding the displayed
C_j^2 M rho^(4-2sigma) bound. This is not uniform in the stage.
It cannot be used after choosing rho from epsilon uniformly.

On a truncated annulus, Cauchy--Schwarz against the natural
positive q g'/g measure leaves a mark-mass factor O(zeta^(-sigma)).
That divergence is correctly retained. The receiver-exchange
formula is also exact: averaging the original integral with
its (v,w)->(v+w,-w) transform produces

    -1/2 int gg' Delta U
        [((b_v+b_w)/2)Delta phi
          +((phi_v+phi_w)/2)(b_w-b_v)].

The second summand does not vanish by increment evenness. It is
the receiver coefficient increment at the same mark. No spatial
or velocity regularity premise has paid it.

Finally, the reference Duhamel term evaluates the actual forcing
along reference future paths. An estimate on actual occupation
does not change that measure by itself. The source explicitly
leaves this transfer open and does not treat BAT's integrated
age work as an instantaneous receiving bound.

## 5. Status after review

FPR26 rigorously pays the coarse contribution and identifies
one common fine harmonic remainder. It has not proved that
remainder small. Even that additional estimate would first
pay the receiving work and corresponding reference cross map;
the unrestricted actual full-backward-test bound and HBT21
immutable source sign remain further obligations. No target
resolution or broader proper-class theorem follows from this
audit.
