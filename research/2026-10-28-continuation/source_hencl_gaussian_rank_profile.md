# Gaussian ranks give all spatial moments in the two-density diagnostic

Date: 2026-10-28. Author: /root/l1_countertest.
Status: direct HFS corollary; independent check requested.
The HTC/HBP deterministic and non-stable scope is unchanged.

In HFS replace the Cauchy rank density by

    eta_G(r)=(2pi)^(-1/2) exp(-r^2/2),
    Psi_G(r)=integral_{-infinity}^r eta_G(a)da.

The positive smooth profile makes both CDFs continuous and strictly
increasing at every time, exactly as in HFS1--2. Full tagged spatial
support, nonatomic marginals, segregated Lp occupations and currents,
uniformly opposite path speeds, and strictly changing cross-ranks all
remain valid for each prescribed 1<=p<2.

Every unit tile is preserved by the construction. On a compact time
strip, only finitely many second tile indices correspond to each first
index. The sums of the Gaussian profile's suprema on unit intervals,
and of their pth powers, are finite. These are precisely the sums used
in HFS2 for global Lp and in HFS3 for the HBP expected variation and
sup-norm budgets. Thus the resulting velocities are still bounded and
cadlag with finite expected total variation on compact time intervals.

If R is the uncut color rank, then R has density eta_G. The tiled map
has bounded displacement, so its color-zero position satisfies

    |X^0_t-(R+t)|<=C,

and the color-one position satisfies |X^1_t-(R-t)|<=C, with a fixed C.
Consequently ALL positive spatial moments are finite, uniformly on
every compact time interval. In particular the spatial second moments
required for the martingale-comparison probe are available. This uses
no velocity martingale hypothesis; the constructed paths remain
deterministic from their initial color rank.

The Gaussian profile strengthens HFS's moment conclusion and does not
modify the underlying homeomorphism, packing, or any coefficient claim.
