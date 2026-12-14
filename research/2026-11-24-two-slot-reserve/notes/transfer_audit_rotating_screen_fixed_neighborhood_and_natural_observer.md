# Independent audit of the fixed-neighborhood and natural-observer screen bounds

Date: 24 November 2026 UTC. Reviewer: `/root/current_transfer`.
Candidate: `challenge_rotating_screen_fixed_neighborhood_and_natural_observer.md`,
exact Git blob **1536fee116c7cc98067c873ef4e3fd828b98f2de**.
Verdict: **NO_GAP_FOUND in the declared conditional actual-history scope**.

The complete candidate was read. Its source is RSH38, exact blob
05fec1305fd6a28c0be26d8963bd4a61f4a6e362. My independent audit of
that version is `transfer_audit_rotating_screen_native_fidelity.md`,
blob 5efe14b7cd92d2ae53567d49f08b1709e5d38785. The present review
checks the two new extensions; the original normalization, source
Dynkin inequality, conditional proposal construction and true-exit
requirements remain exactly those reviewed there.

## 1. Fixed initial boxes

Conditioning first on the initial phase is legitimate. The forced mark
set can depend measurably on that known phase and normalized time,
without using the future small-proposal path. Conditional on each such
initial phase and its specified large-proposal configuration, the small
noise retains the same martingale and quadratic-variation bounds.
The constants are uniform on the two compact initial boxes, so the
resulting probabilities may then be integrated against the original
labeled cohort measures.

At a rare initial phase, choose the sign of the normal jump away from
the initial offset Y-2; at offset zero either sign is fixed measurably.
The endpoint normal magnitude is then at least 4 rho minus the small
noise, independently of the size of the initial offset. Its upper
bound is d_*/8+5 rho plus that noise. The first is strictly larger than
2 rho, and the second is smaller than d_* for the declared sufficiently
small rho. Thus the same escape event hits the ACTUAL zero-color0
collar. Its mark intensity is comparable to rho^-sigma uniformly in
the initial phase. The wider-scale event used when
rho<=C_0 epsilon_k^(1/sigma) has the same property after the fixed
multiple A_0 is chosen and epsilon_k is sufficiently small.

For a common initial phase, the mark center (2-Y_0)/l_2(u) is uniformly
bounded above and away from zero. Its window has width comparable to
rho, and therefore stable intensity comparable to rho. The deterministic
endpoint has normal coordinate exactly two. The small-noise margin
places the true endpoint inside the zero-color1 slab. The set of
tangential landing points is compact as the initial point and time
vary; enlarging the declared collar once, with a strict margin, covers
that set. The same compact-path or true-exit requirement as in RSH is
essential for a stopped formulation and is explicitly retained.

These checks establish the two uniform loss estimates used in the
original optimization. The bound

    B_native >= c min(w, epsilon_k w^(1/(sigma+1)))

therefore follows with the same range and small-epsilon qualifications.
The initial boxes need not shrink with rho. Their positive labeled mass
remains an actual hypothesis, not a conclusion about arbitrary terminal
snapshots.

## 2. Natural observer

Replacing eta=pk by eta=p in the already verified covariance and stable
scaling calculation removes precisely the factor sqrt(k) in r_v.
Consequently the activity is the fixed positive number

    epsilon_* = [2(m+1)/A]^(sigma/2).

The direction l(u), its nonzero normal component on the early interval,
and the relevant compact landing geometry are unchanged.

With initial normal offset at most d_*/8 and a forced displacement away
from that offset in a fixed interior subinterval of [d_*/3,d_*/2],
the deterministic endpoint has normal magnitude between d_*/3 and
5d_*/8. Hence there is a fixed positive margin to zero, to the boundary
d_*, and, for sufficiently small rho, to 2rho. Include the corresponding
compact tangential landing set in the declared R_* collar, as the
candidate explicitly requires. Choose a single positive noise tolerance
a_* smaller than these normal, tangential and true-domain margins.

The forced marks lie in a fixed nonzero annulus. Taking a smaller fixed
proposal cutoff r_cut is compatible with that annulus. Since sigma<2,
C epsilon_* r_cut^(2-sigma) tends to zero, so the conditional Doob
failure probability can be made at most one half without assuming
epsilon_* is small. The no-other-large-PROPOSAL event then has strictly
positive probability

    epsilon_* lambda J_*
      exp[-epsilon_* Lambda theta nu_sigma(|h|>=r_cut)].

This probability can be extremely small, but every quantity in it is
fixed before p,k,H and rho are varied. Combining it with the conditional
small-noise success probability gives a uniform positive chance of
ending at v_0=0 from each rare initial phase. The original own-deficit
Dynkin budget therefore gives B_native>=c_* w. No common initial mass
is needed for this second conclusion.

## 3. Scope of the consequence

For w=1/k, the natural-observer conclusion is incompatible with a
budget C/H when H/k tends to infinity, at every fixed stable order
0<sigma<2. It applies only when the stated actual preceding interval,
rare initial mass, final zero collar and true path-domain hypotheses
all hold. It does not infer initial rare mass from an endpoint atom,
exclude all geometries, or cover arbitrary late creation of a rare
population. A local patch with proportionally less rare mass receives
only that proportion of the lower bound. No unrestricted current
comparison or resolution of the original Hölder target follows.

No correction to the reviewed candidate bytes is requested.
